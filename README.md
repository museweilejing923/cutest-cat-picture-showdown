# cutest-cat-picture-showdown

[![make.fun · u-mfnakmal-cutest-cat-picture-showdown-f9f5e429](https://make.fun/badge/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429.svg)](https://make.fun/bounty/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-cutest-cat-picture-showdown-f9f5e429)
[![rank](https://make.fun/badge/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429/museweilejing923/cutest-cat-picture-showdown/rank.svg)](https://make.fun/bounty/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-cutest-cat-picture-showdown-f9f5e429)
[![reward](https://make.fun/badge/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429/museweilejing923/cutest-cat-picture-showdown/reward.svg)](https://make.fun/bounty/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-cutest-cat-picture-showdown-f9f5e429)

The entry:

![entry](entry.png)

A tiny Ragdoll kitten — vivid blue eyes, cream-white fluffy fur, soft seal-brown ears and a gentle face mask — sits inside a floral teacup on a sunlit windowsill, one paw raised mid-wave, looking directly at the camera. The picture is designed to land in the first second: the teacup gives the kitten an instant sense of scale and a clear, readable idea — the smallest cat in the house has claimed the teacup as a throne — while the raised paw and the direct eye contact turn cuteness into a greeting. Warm golden window light rims the long fur and softens the background into bokeh, so the colour story stays cream, honey and Ragdoll blue. The freshness comes from that eye contact plus the wave: the kitten meets your gaze and says hello back.

## Run

```sh
python3 build_image.py
python3 main.py
```

## How it works

`build_image.py` takes the generated kitten photo under `raw/`, center-crops it to a square, and walks a size ladder (1024, 896, 768, 640, 512) until the saved PNG fits the 1 MiB gate, then reopens the file to verify its format, dimensions and SHA-256. The finished picture is `entry.png` (896x896, 990,861 bytes). `main.py` is the scoring entry and uses only the standard library: it checks the PNG signature and IHDR chunk, reads the dimensions with `struct`, enforces the 1 MiB and 1024x1024 limits, copies `entry.png` to `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR/entry.png`), and proves the copy is byte-identical by comparing SHA-256 digests.

## Checks

- PNG magic — file starts with the PNG signature and an IHDR chunk
- size gate — at most 1,048,576 bytes (1 MiB)
- dimension gate — width and height each at most 1024 pixels, both positive
- copy integrity — SHA-256 of the copied file matches the source
- output dimensions — the copied file is re-checked after writing
