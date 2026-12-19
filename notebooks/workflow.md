# Colab workflow map

## End-to-end experiment map

```mermaid
flowchart TD
 subgraph A[1. Environment Setup]
 A1[Mount Google Drive] --> A2[Setup Colab and Applio]
 end
 subgraph B[2. Model Training]
 B1[Drive dataset] --> B2[Preprocess Dataset]
 B2 --> B3[Extract Features]
 B3 --> B4[Generate index]
 B4 --> B5[Train model]
 B5 --> B6[Export weights and index to Drive]
 end
 subgraph C[3. Inference and Evaluation]
 C1[Load trained model and index] --> C3[Run inference]
 C2[New input audio] --> C3
 C3 --> C4[Output audio and listening comparison]
 end
 A2 --> B1
 B6 --> C1
```

This is the conceptual experiment order, not the literal original notebook cell order. See the [reconstructed code notebook](colab_workflow.ipynb).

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
