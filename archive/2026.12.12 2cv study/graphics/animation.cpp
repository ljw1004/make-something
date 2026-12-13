// Repack complete RGBA poses. Stride selects poses while preserving the loop period.
#include <webp/demux.h>
#include <webp/encode.h>
#include <webp/mux.h>
#include <fstream>
#include <iostream>
#include <iterator>
#include <stdexcept>
#include <vector>

static void require(bool ok, const char *message) {
    if (!ok) throw std::runtime_error(message);
}

int main(int argc, char **argv) try {
    require(argc == 3 || argc == 4 || argc == 6,
            "usage: animation source.webp target.webp [stride [first limit]]");
    const int stride = argc >= 4 ? std::stoi(argv[3]) : 1;
    require(stride > 0, "invalid stride");
    std::ifstream file(argv[1], std::ios::binary);
    require(file.good(), "cannot read source");
    std::vector<uint8_t> bytes((std::istreambuf_iterator<char>(file)), {});
    WebPData source{bytes.data(), bytes.size()};
    auto decoder = WebPAnimDecoderNew(&source, nullptr);
    WebPAnimInfo info;
    require(decoder && WebPAnimDecoderGetInfo(decoder, &info) && info.frame_count > 1,
            "expected an animated WebP");
    WebPAnimEncoderOptions options;
    WebPConfig config;
    require(WebPAnimEncoderOptionsInit(&options) && WebPConfigInit(&config), "libwebp version mismatch");
    options.anim_params.bgcolor = 0;
    options.anim_params.loop_count = info.loop_count;
    options.kmax = 0;
    config.method = 3;
    config.quality = 45;
    config.alpha_quality = 65;
    auto encoder = WebPAnimEncoderNew(info.canvas_width, info.canvas_height, &options);
    require(encoder, "cannot initialise encoder");
    // Decode through the start of the selection to reconstruct delta frames.
    const unsigned first = argc == 6 ? std::stoul(argv[4]) : 0;
    const unsigned limit = argc == 6 ? std::stoul(argv[5]) : info.frame_count;
    require(first < limit && limit <= info.frame_count, "invalid frame interval");
    int end = 0, origin = 0;
    for (unsigned i = 0; i < limit; ++i) {
        uint8_t *rgba;
        const int start = end;
        require(WebPAnimDecoderGetNext(decoder, &rgba, &end), "frame decode failed");
        if (i == first) origin = start;
        if (i < first || (i - first) % stride) continue;
        WebPPicture frame;
        require(WebPPictureInit(&frame), "cannot initialise picture");
        frame.use_argb = 1;
        frame.width = info.canvas_width;
        frame.height = info.canvas_height;
        require(WebPPictureImportRGBA(&frame, rgba, 4 * frame.width), "frame import failed");
        require(WebPAnimEncoderAdd(encoder, &frame, start - origin, &config), "frame encode failed");
        WebPPictureFree(&frame);
    }
    WebPAnimDecoderDelete(decoder);
    require(WebPAnimEncoderAdd(encoder, nullptr, end - origin, nullptr), "invalid end time");
    WebPData output;
    require(WebPAnimEncoderAssemble(encoder, &output), "cannot assemble animation");
    WebPAnimEncoderDelete(encoder);
    std::ofstream dest(argv[2], std::ios::binary);
    dest.write(reinterpret_cast<const char *>(output.bytes), output.size);
    dest.close();
    WebPDataClear(&output);
    require(dest.good(), "cannot write target");
    return 0;
} catch (const std::exception &e) {
    std::cerr << e.what() << '\n';
    return 1;
}
