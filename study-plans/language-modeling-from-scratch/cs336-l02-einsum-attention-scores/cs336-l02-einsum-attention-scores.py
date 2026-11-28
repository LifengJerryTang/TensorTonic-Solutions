import torch

def attention_scores(q: torch.Tensor, k: torch.Tensor, num_heads: int) -> torch.Tensor:
    """
    Returns scores of shape (batch, heads, query_length, key_length).
    """
    B, S_q, D = q.shape
    _, S_k, _ = k.shape
    H = num_heads

    d_h = int(D / H)

    Q = q.reshape(B, S_q, H, d_h).transpose(1, 2)
    K = k.reshape(B, S_k, H, d_h).transpose(1, 2)

    A = torch.einsum("bhir,bhjr->bhij", Q, K) / (d_h ** 0.5)

    return A

    
        
    
