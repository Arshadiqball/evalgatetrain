# evalgatetrain

**A checkpoint that scores lower than the previous one on your canaries is discarded.**

Keeps a checkpoint only when its canary score is greater than or equal to the previous score.

Python 3.11 or newer. The standard library is the whole dependency list. No API keys.

## Test

```bash
python test_evalgatetrain.py
```

## API

`consider`

## License

MIT
