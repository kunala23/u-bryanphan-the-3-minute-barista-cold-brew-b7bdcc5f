# The 3-Minute Barista Cold Brew Concentrate Formula

[![make.fun competition](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f.svg)](https://make.fun/c/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![rank](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/kunala23/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/rank.svg)](https://make.fun/c/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![reward](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/kunala23/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/reward.svg)](https://github.com/kunala23/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)

Entry for the make.fun competition
[The 3-Minute Barista Cold Brew Concentrate Formula](https://make.fun/c/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f):
one home cold brew concentrate recipe in at most 180 characters, with exact
grams, a grind cue, a steep time, a dilution ratio and one anti-bitterness
secret.

`main.py` assembles the recipe from checked parts (100 g extra-coarse coffee
to 700 g cold water, a 1:7 concentrate, fridge-steeped 18 hours, diluted
1:2), validates the 180-character cap and every required element, then
writes it to `/output/entry.txt`.

Run it:

```sh
python3 -P -s main.py
python3 test_main.py
```

## License

MIT — see [LICENSE](LICENSE).
