import numpy as np

def partitioned_inverse(M, k):
    M = np.array(M)
    E = M[:k,:k]
    f = M[:k,k:]
    G = M[k:,:k]
    H = M[k:,k:]
    h = np.linalg.inv(H)
    S = E - (f @ h @ G)
    P = np.linalg.inv(S)
    Q = -P@f@h
    R = -h@G@P
    T = h + h@G@P@f@h
    m = np.block([
        [P,Q],
        [R,T]
    ])
    return m
def block_slogdet(M, k):
    M = np.array(M)
    E = M[:k,:k]
    f = M[:k,k:]
    G = M[k:,:k]
    H = M[k:,k:]
    h = np.linalg.inv(H)
    S = E - (f @ h @ G)
    signs,logs = np.linalg.slogdet(S)
    signh,logh = np.linalg.slogdet(H)
    sign = signs*signh
    logm = logs+logh   
    return sign,logm
def bordered_inverse(A_inv, b, c):
    A_inv = np.array(A_inv)
    b = np.array(b).reshape(-1,1)
    c = np.array(c)
    s = (c - b.T @ A_inv @ b).item()
    if abs(s)<1e-12:
        raise ValueError("Matrix is not invertible")
    si = 1.0/s
    p = A_inv + si*(A_inv @ b @ b.T @ A_inv)
    q = si*(-A_inv @ b)
    r = -si * (b.T @ A_inv)
    t = np.array([[si]])
    mi = np.block([
        [p,q],
        [r,t]
    ]) 
    return mi    