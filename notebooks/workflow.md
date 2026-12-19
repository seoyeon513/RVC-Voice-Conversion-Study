# Colab workflow map

A reconstruction of the functional sections documented in the notebook guide, not executable training code or a verbatim cell listing.

| Phase | Recorded notebook sections |
|---|---|
| Environment | Install Applio; Mount Google Drive; Setup runtime environment |
| Preparation | Setup model parameters; Preprocess Dataset |
| Features | Extract Features; Generate index file |
| Training | Download Pretraineds; Start Training |
| Export | Export model |
| Inference | Infer; Sync with Google Drive; Download model; Run Inference |
| Optional processing | Enable post-processing effects for inference |

The table groups sections by purpose rather than asserting their original cell order. See [original notebook structure](notebook-guide.md) and [upstream Applio](https://github.com/IAHispano/Applio).

## Local metadata analysis

From the repository root, with Python 3:

```sh
python code/analyze_dataset.py
python code/validate_config.py
```

These AI-assisted post-experiment scripts use only the standard library and public metadata. They do not reproduce model training.
