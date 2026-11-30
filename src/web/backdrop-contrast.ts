export type Ink = 'dark' | 'light';

const linear = Float64Array.from({length: 256}, (_, byte) => {
  const value = byte / 255;
  return value <= 0.04045 ? value / 12.92 : ((value + 0.055) / 1.055) ** 2.4;
});

// A summed-area table lets every background pixel contribute to the blur
// estimate while keeping the cost per text pixel independent of blur radius.
function colorSums(pixels: ImageData): Uint32Array {
  const {data, width, height} = pixels;
  const stride = (width + 1) * 3;
  const sums = new Uint32Array(stride * (height + 1));
  for (let y = 0; y < height; y++) {
    let red = 0, green = 0, blue = 0;
    for (let x = 0; x < width; x++) {
      const source = (y * width + x) * 4;
      const target = (y + 1) * stride + (x + 1) * 3;
      red += data[source]; green += data[source + 1]; blue += data[source + 2];
      sums[target] = red + sums[target - stride];
      sums[target + 1] = green + sums[target + 1 - stride];
      sums[target + 2] = blue + sums[target + 2 - stride];
    }
  }
  return sums;
}

// Paint and measure the same softened artwork pixels so the contrast decision
// also holds at boundaries between bright and dark artwork.
export function blurBackdrop(pixels: ImageData, radius: number) {
  const {width, height, data} = pixels;
  const sums = colorSums(pixels);
  const stride = (width + 1) * 3;
  for (let y = 0; y < height; y++) {
    const top = Math.max(0, y - radius), bottom = Math.min(height, y + radius + 1);
    for (let x = 0; x < width; x++) {
      const left = Math.max(0, x - radius), right = Math.min(width, x + radius + 1);
      const area = (bottom - top) * (right - left);
      const offset = (y * width + x) * 4;
      for (let i = 0; i < 3; i++) {
        data[offset + i] = (sums[bottom * stride + right * 3 + i] - sums[top * stride + right * 3 + i]
          - sums[bottom * stride + left * 3 + i] + sums[top * stride + left * 3 + i]) / area;
      }
    }
  }
}

export function luminance(data: Uint8ClampedArray, i: number) {
  return 0.2126 * linear[data[i]] + 0.7152 * linear[data[i + 1]] + 0.0722 * linear[data[i + 2]];
}

/** Mix toward white or black in linear light, rounding to the safe side of the limit. */
export function clampLuminance(data: Uint8ClampedArray, i: number, ink: Ink, limit: number) {
  const value = luminance(data, i);
  const lift = ink === 'dark';
  if (lift ? value >= limit : value <= limit) return;
  const keep = lift ? (1 - limit) / (1 - value) : limit / value;
  for (let channel = i; channel < i + 3; channel++) {
    const adjusted = linear[data[channel]] * keep + (lift ? 1 - keep : 0);
    const srgb = adjusted <= 0.0031308 ? 12.92 * adjusted : 1.055 * adjusted ** (1 / 2.4) - 0.055;
    data[channel] = lift ? Math.ceil(srgb * 255) : Math.floor(srgb * 255);
  }
}
