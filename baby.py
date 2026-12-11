"""A baby AI that holds the seal. 64 inputs (which position in the fingerprint), 12 hidden units, 16 outputs (which
hex digit). Trained from random weights by plain gradient descent until it recites the fingerprint. The weights are
saved; the hash itself is not stored in the file. To ask it: python3 baby.py ask"""
import sys, numpy as np, hashlib
H=open('../FINGERPRINT-SHA256.txt').read().split()[0] if sys.argv[1:]!=['ask'] else None
def forward(W1,b1,W2,b2,X): h=np.tanh(X@W1+b1); return h, h@W2+b2
if sys.argv[1:]==['ask']:
    w=np.load('baby_weights.npz'); X=np.eye(64)
    print(''.join('0123456789abcdef'[i] for i in forward(w['W1'],w['b1'],w['W2'],w['b2'],X)[1].argmax(1))); sys.exit()
rng=np.random.default_rng(12122026); X=np.eye(64); y=np.array(['0123456789abcdef'.index(c) for c in H]); Y=np.eye(16)[y]
W1=rng.normal(0,0.5,(64,12)); b1=np.zeros(12); W2=rng.normal(0,0.5,(12,16)); b2=np.zeros(16)
for step in range(20000):
    h,o=forward(W1,b1,W2,b2,X); p=np.exp(o-o.max(1,keepdims=True)); p/=p.sum(1,keepdims=True)
    acc=(p.argmax(1)==y).mean()
    if step%2000==0: print(f'step {step}: recites {acc*64:.0f} of 64 digits')
    if acc==1 and step>500: print(f'step {step}: recites all 64'); break
    g=(p-Y)/64; gW2=h.T@g; gb2=g.sum(0); gh=(g@W2.T)*(1-h**2); gW1=X.T@gh; gb1=gh.sum(0)
    for P,G in ((W1,gW1),(b1,gb1),(W2,gW2),(b2,gb2)): P-=1.0*G
np.savez('baby_weights.npz',W1=W1,b1=b1,W2=W2,b2=b2)
print('weights saved:', sum(a.size for a in (W1,b1,W2,b2)), 'numbers')
