# Week-9: Attention Visualization in BERT and GPT-2

## Aim

To implement and visualize the attention mechanisms of BERT and GPT-2 using pretrained Transformer models and compare their attention patterns using heatmaps.

## Objectives

- Understand attention mechanisms in Transformer models.
- Load pretrained BERT and GPT-2 models.
- Extract actual attention weights from the models.
- Visualize attention weights using heatmaps.
- Compare bidirectional and causal attention mechanisms.

## Technologies Used

- Python
- PyTorch
- Hugging Face Transformers
- Matplotlib
- Seaborn
- Google Colab / Jupyter Notebook

## Installation

Install the required Python libraries:

```bash
pip install torch transformers matplotlib seaborn
```

## Models Used

- **BERT (bert-base-uncased):** Uses bidirectional attention, allowing tokens to attend to tokens on both sides.
- **GPT-2 (gpt2):** Uses causal attention, allowing tokens to attend only to previous tokens and themselves.

## Procedure

1. Import the required Python libraries.
2. Load the pretrained BERT and GPT-2 models and their tokenizers.
3. Accept an input sentence from the user.
4. Tokenize the input sentence using both models.
5. Extract attention weights from the last Transformer layer.
6. Select the first attention head.
7. Generate attention heatmaps using Seaborn and Matplotlib.
8. Compare and analyze the attention patterns of both models.

## Observations

| BERT | GPT-2 |
|---|---|
| Bidirectional attention | Causal attention |
| Attends to tokens on both sides | Attends to previous tokens and itself |
| Encoder-based architecture | Decoder-based architecture |
| Suitable for language understanding | Suitable for text generation |

## Expected Output

- BERT and GPT-2 tokenized input sentences.
- Attention tensor dimensions.
- BERT attention heatmap.
- GPT-2 attention heatmap.
- Comparison of attention patterns.

## How to Run

1. Open `Week9.ipynb` in Google Colab or VS Code.
2. Install the required dependencies.
3. Execute all the code cells.
4. Enter an input sentence when prompted.
5. Observe and compare the generated attention heatmaps.

## Result

The experiment demonstrates the visualization of attention weights in BERT and GPT-2 and illustrates the differences between bidirectional and causal attention mechanisms.

## Conclusion

This experiment helps in understanding how Transformer models process relationships between tokens through attention mechanisms. BERT considers bidirectional context, whereas GPT-2 follows a causal attention mechanism for sequential language processing.
