# Finite verification

Use Python 3.10 or later with NumPy. In the repository root run

```sh
python3 verification/verify.py
```

The test forms the history Gram matrix for one to four virtual spins and checks the inverse threshold in both regimes. A successful run ends with `OK`. The assertions in [the script](verify.py) apply to the displayed finite cases. The general statements require the [proof](../science/result.md).
