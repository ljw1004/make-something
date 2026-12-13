// Compose the rendered model and its shadows separately from the watercolour.
import {readFileSync} from 'node:fs';
import {chromium} from 'playwright';

const [, , model, output] = process.argv;
const png = file => 'data:image/png;base64,' + readFileSync(file).toString('base64');
const gate = png(new URL('./farm-gate.png', import.meta.url));
const browser = await chromium.launch();
try {
  const page = await browser.newPage({viewport:{width:780, height:1688}});
  await page.setContent(`<!doctype html><style>
    body {margin:0; overflow:hidden; background:url(${gate}) center -113px / 100% 1801px no-repeat}
    /* Extend the bare earth under the description and keep the poppies clear of the links. */
    .ground {position:absolute; inset:0; background:inherit; background-position:center 39%; background-size:100% 200%;
      mask-image:linear-gradient(transparent 780px,black 1010px)}
    .flowers {position:absolute; width:100%; height:100%; right:-41%; bottom:-65px; background:inherit;
      background-position:center bottom; background-size:100% auto;
      mask-image:linear-gradient(to right,transparent,black 31%),linear-gradient(transparent 62%,black 72%);
      mask-composite:intersect}
    .car {position:absolute; top:236px; left:50px}
    .car::before {content:''; position:absolute; top:232px; left:53px; width:564px; height:100px;
      transform:rotate(-6deg); border-radius:50%; background:#271a1570; filter:blur(15px)}
    img {display:block; filter:drop-shadow(5px 13px 10px #321c1459)}
  </style><div class="ground"></div><div class="flowers"></div><div class="car"><img src="${png(model)}"></div>`);
  await page.screenshot({path:output});
} finally {
  await browser.close();
}
