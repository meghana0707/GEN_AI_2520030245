# Week 8 – Attention Mechanisms

## Experiment Title

Implementation of Scaled Dot-Product Attention and Multi-Head Attention using PyTorch.

## Aim

To implement Scaled Dot-Product Attention and Multi-Head Attention using PyTorch and understand how attention mechanisms help models focus on important information in input sequences.

## Technologies Used

- Python
- PyTorch

## Libraries Required

```bash
pip install torch numpy
```

## Implementation

1. Import the required PyTorch library.
2. Create Query, Key, and Value tensors.
3. Implement Scaled Dot-Product Attention.
4. Calculate attention scores by multiplying Query and Key.
5. Scale the scores using the square root of the key dimension.
6. Apply Softmax to calculate attention weights.
7. Multiply attention weights with Value to get the attention output.
8. Implement Multi-Head Attention using PyTorch.
9. Split the input into multiple attention heads.
10. Calculate attention weights for each head.
11. Combine the outputs from all attention heads.
12. Display attention weights, output tensors, and their shapes.

## Execution

Run the following command:

```bash
python main.py
```

## Output

### 1. Scaled Dot-Product Attention

```text
Scaled Dot-Product Attention
--------------------------------
Query Shape: torch.Size([1, 3, 4])
Key Shape: torch.Size([1, 3, 4])
Value Shape: torch.Size([1, 3, 4])

Attention Weights:
tensor([[[0.4980, 0.4094, 0.0926],
         [0.5029, 0.2559, 0.2412],
         [0.3865, 0.5895, 0.0240]]])

Attention Output:
tensor([[[-0.7911,  0.9767,  0.8374,  0.0463],
         [-0.8772,  1.2701,  0.7854,  0.0507],
         [-0.7025,  0.5868,  0.9809, -0.1076]]])

Output Shape: torch.Size([1, 3, 4])
```

### 2. Multi-Head Attention

```text
Multi-Head Attention
--------------------------------
Input Shape: torch.Size([1, 3, 8])
Number of Heads: 2
Attention Weights Shape: torch.Size([1, 2, 3, 3])

Multi-Head Attention Output:
tensor([[[-0.1974, -0.2560,  0.1043, -0.1949,  0.2194,  0.0688, -0.2297,
           0.1386],
         [-0.2374, -0.3604,  0.0395, -0.2167,  0.3863,  0.2171,
          -0.1884,  0.0802],
         [-0.2021, -0.3141,  0.0934, -0.2429,  0.2883,  0.0999,
          -0.1999,  0.1533]]])

Output Shape: torch.Size([1, 3, 8])
```

*Note: Tensor values may vary depending on random initialization and execution environment.*

## Key Concepts

### 1. Query, Key, and Value

- **Query (Q):** Represents what information we are looking for.
- **Key (K):** Represents the information available in the input.
- **Value (V):** Contains the actual information used to generate the output.

### 2. Scaled Dot-Product Attention

It calculates the similarity between Query and Key, applies Softmax, and uses the resulting attention weights to combine the Value vectors.

Formula:

Attention(Q, K, V) = Softmax(QKᵀ / √dₖ)V

### 3. Attention Weights

Attention weights represent how much importance each input position receives while calculating the output.

### 4. Multi-Head Attention

Multi-Head Attention uses multiple attention heads to focus on different parts of the input at the same time.

### 5. Softmax

Softmax converts attention scores into probability values between 0 and 1.

## Result

Successfully implemented Scaled Dot-Product Attention and Multi-Head Attention using PyTorch. The program calculated attention weights, generated attention outputs, and displayed the corresponding tensor shapes.

## Conclusion

This experiment demonstrates how attention mechanisms work in deep learning models. It helps understand how Scaled Dot-Product Attention calculates attention weights and how Multi-Head Attention focuses on different parts of input sequences.

## Files

- `main.py` – Python implementation of attention mechanisms.
- `requirements.txt` – Required Python libraries.
- `README.md` – Experiment documentation.
