"""Makes digits.json for lesson 16.7: 500 of scikit-learn's handwritten digits,
each as [digit, PCA x, y, t-SNE x, y], and the three nearest neighbours of each
one in the 64-pixel space. Needs scikit-learn."""
import json
from pathlib import Path

import numpy as np
from sklearn.datasets import load_digits
from sklearn.decomposition import PCA
from sklearn.manifold import TSNE

X, y = load_digits(return_X_y=True)
pick = np.random.default_rng(0).permutation(len(X))[:500]
unit = lambda Z: ((Z - Z.min(0)) / (Z.max(0) - Z.min(0))).round(3)
pca = unit(PCA(2).fit_transform(X)[pick])
tsne = unit(TSNE(2, perplexity=30, random_state=0, init="pca").fit_transform(X)[pick])
D = ((X[pick][:, None] - X[pick][None]) ** 2).sum(2)
np.fill_diagonal(D, np.inf)
Path(__file__).with_name("digits.json").write_text(json.dumps(
    {"d": [[int(k), *p, *q] for k, p, q in zip(y[pick], pca.tolist(), tsne.tolist())], "n": np.argsort(D, 1)[:, :3].tolist()},
    separators=(",", ":")))
