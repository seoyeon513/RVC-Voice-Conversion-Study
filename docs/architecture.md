# Experiment architecture

This diagram describes the recorded Applio/RVC workflow, not an independently implemented neural network.

```mermaid
flowchart TD
 A[Audio preparation] --> B[Dataset slicing]
 B --> C[ContentVec features]
 B --> D[Pitch features]
 C --> E[Training manifest]
 D --> E
 E --> F[RVC training]
 C --> G[Retrieval index]
 F --> H[Model checkpoint]
 H --> I[Inference]
 G --> I
 I --> J[Listening evaluation]
```

The observed configuration records 40 kHz audio, hop length 400, FFT length 2048, 125 mel channels, 192 hidden channels and six layers. The upsampling rates 10, 10, 2, 2 multiply to 400, matching the hop length. These are recorded configuration values, not a claim of a newly designed architecture.

See [configuration](../models/observed_config.json) and [notebook guide](../notebooks/notebook-guide.md). The public repository does not include voice recordings or trained weights.
