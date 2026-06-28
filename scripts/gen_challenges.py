"""Generate LeetCode-style coding challenges for chapters 4-19.

Each problem is pure-Python (stdlib only) so it runs fast in Pyodide. Chapters
1-3 are authored by hand and left untouched. Writes
public/chapters/NN/challenges.json and adds the asset to manifest.json.

Run from the repo root:  python3 scripts/gen_challenges.py
"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "public", "chapters")

# Each challenge: topic, title, difficulty, description (markdown + $LaTeX$),
# examples, constraints, hints, entry, starter, tests[{call, expected, hidden}].
CH = {
    "04": [
        {
            "topic": "Cost Functions", "title": "Mean Squared Error", "difficulty": "Easy",
            "description": "Chapter 4 trains models by minimizing the **MSE** cost:\n\n$$\\text{MSE} = \\frac{1}{n}\\sum_{i=1}^{n}\\left(\\hat{y}_i - y_i\\right)^2$$\n\nImplement `mse(y_true, y_pred)`.",
            "examples": [{"input": "[1,2,3], [1,2,3]", "output": "0.0"}, {"input": "[0,0], [3,4]", "output": "12.5"}],
            "constraints": ["Lists equal length, non-empty."],
            "entry": "mse",
            "starter": "def mse(y_true, y_pred):\n    # your code here\n    pass\n",
            "tests": [
                {"call": "abs(mse([1,2,3],[1,2,3])) < 1e-9", "expected": "0 for exact predictions"},
                {"call": "abs(mse([0,0],[3,4]) - 12.5) < 1e-9", "expected": "(9+16)/2"},
                {"call": "abs(mse([1,2],[2,4]) - 2.5) < 1e-9", "expected": "general case", "hidden": True},
            ],
        },
        {
            "topic": "Logistic Regression", "title": "Sigmoid", "difficulty": "Easy",
            "description": "Logistic regression squashes its output through the **logistic (sigmoid)** function:\n\n$$\\sigma(z) = \\frac{1}{1 + e^{-z}}$$\n\nImplement `sigmoid(z)` returning a float.",
            "examples": [{"input": "0", "output": "0.5"}],
            "constraints": ["Use math.exp."],
            "entry": "sigmoid",
            "starter": "import math\n\ndef sigmoid(z):\n    # your code here\n    pass\n",
            "tests": [
                {"call": "abs(sigmoid(0) - 0.5) < 1e-9", "expected": "sigmoid(0) == 0.5"},
                {"call": "sigmoid(100) > 0.99", "expected": "saturates near 1"},
                {"call": "sigmoid(-100) < 0.01", "expected": "saturates near 0", "hidden": True},
            ],
        },
        {
            "topic": "Gradient Descent", "title": "Gradient Descent Step", "difficulty": "Medium",
            "description": "One gradient descent update over a parameter vector:\n\n$$\\theta \\leftarrow \\theta - \\eta \\,\\nabla_\\theta$$\n\nImplement `gd_step(theta, grad, lr)` returning the new list of parameters.",
            "examples": [{"input": "theta=[1,1], grad=[2,4], lr=0.1", "output": "[0.8, 0.6]"}],
            "constraints": ["theta and grad equal length."],
            "hints": ["Subtract lr*grad component-wise."],
            "entry": "gd_step",
            "starter": "def gd_step(theta, grad, lr):\n    # your code here\n    pass\n",
            "tests": [
                {"call": "[round(x,4) for x in gd_step([1,1],[2,4],0.1)] == [0.8,0.6]", "expected": "one step"},
                {"call": "gd_step([0,0],[0,0],0.5) == [0,0]", "expected": "zero gradient -> unchanged", "hidden": True},
            ],
        },
    ],
    "05": [
        {
            "topic": "Impurity Measures", "title": "Gini Impurity", "difficulty": "Medium",
            "description": "A CART split is chosen to lower the **Gini impurity** of a node. Given class counts:\n\n$$G = 1 - \\sum_{k} p_k^2, \\quad p_k = \\frac{\\text{count}_k}{\\sum_j \\text{count}_j}$$\n\nImplement `gini(counts)`.",
            "examples": [{"input": "[50, 50]", "output": "0.5"}, {"input": "[10, 0]", "output": "0.0", "explanation": "pure node"}],
            "constraints": ["counts non-negative, total > 0."],
            "entry": "gini",
            "starter": "def gini(counts):\n    # your code here\n    pass\n",
            "tests": [
                {"call": "abs(gini([50,50]) - 0.5) < 1e-9", "expected": "50/50 split -> 0.5"},
                {"call": "abs(gini([10,0]) - 0.0) < 1e-9", "expected": "pure node -> 0"},
                {"call": "abs(gini([1,1,1,1]) - 0.75) < 1e-9", "expected": "4 equal classes", "hidden": True},
            ],
        },
        {
            "topic": "Impurity Measures", "title": "Entropy", "difficulty": "Medium",
            "description": "The alternative impurity measure is **entropy** (in bits):\n\n$$H = -\\sum_{k} p_k \\log_2 p_k$$\n\nClasses with zero count contribute 0. Implement `entropy(counts)`.",
            "examples": [{"input": "[50, 50]", "output": "1.0"}, {"input": "[10, 0]", "output": "0.0"}],
            "constraints": ["Treat $0\\log0 = 0$."],
            "hints": ["Skip classes whose count is 0."],
            "entry": "entropy",
            "starter": "import math\n\ndef entropy(counts):\n    # your code here\n    pass\n",
            "tests": [
                {"call": "abs(entropy([50,50]) - 1.0) < 1e-9", "expected": "even split -> 1 bit"},
                {"call": "abs(entropy([10,0]) - 0.0) < 1e-9", "expected": "pure -> 0"},
                {"call": "abs(entropy([1,1,1,1]) - 2.0) < 1e-9", "expected": "4 classes -> 2 bits", "hidden": True},
            ],
        },
    ],
    "06": [
        {
            "topic": "Voting", "title": "Hard Majority Vote", "difficulty": "Easy",
            "description": "A **hard voting** ensemble predicts the class that gets the most votes across classifiers. Given a list of predicted labels, implement `majority_vote(votes)` returning the most common label (on a tie, return the smallest label).",
            "examples": [{"input": "[1, 0, 1, 1, 0]", "output": "1"}],
            "constraints": ["votes non-empty."],
            "hints": ["collections.Counter helps; break ties by label value."],
            "entry": "majority_vote",
            "starter": "from collections import Counter\n\ndef majority_vote(votes):\n    # your code here\n    pass\n",
            "tests": [
                {"call": "majority_vote([1,0,1,1,0]) == 1", "expected": "1 wins 3-2"},
                {"call": "majority_vote([0,1]) == 0", "expected": "tie -> smallest label"},
                {"call": "majority_vote([2,2,3,3,3]) == 3", "expected": "general", "hidden": True},
            ],
        },
        {
            "topic": "Voting", "title": "Soft Voting", "difficulty": "Medium",
            "description": "A **soft voting** ensemble averages predicted class probabilities and picks the argmax. Given a list of probability vectors (one per classifier), implement `soft_vote(probas)` returning the index of the class with the highest average probability.",
            "examples": [{"input": "[[0.7,0.3],[0.4,0.6],[0.6,0.4]]", "output": "0", "explanation": "avg = [0.566, 0.433]"}],
            "constraints": ["All vectors equal length; at least one classifier."],
            "entry": "soft_vote",
            "starter": "def soft_vote(probas):\n    # your code here\n    pass\n",
            "tests": [
                {"call": "soft_vote([[0.7,0.3],[0.4,0.6],[0.6,0.4]]) == 0", "expected": "class 0 wins on average"},
                {"call": "soft_vote([[0.1,0.9]]) == 1", "expected": "single classifier", "hidden": True},
            ],
        },
    ],
    "07": [
        {
            "topic": "Preprocessing", "title": "Mean Centering", "difficulty": "Easy",
            "description": "PCA requires the data to be **centered** (zero mean). Implement `mean_center(xs)` subtracting the mean of the list from every element.",
            "examples": [{"input": "[1, 2, 3]", "output": "[-1.0, 0.0, 1.0]"}],
            "constraints": ["xs non-empty."],
            "entry": "mean_center",
            "starter": "def mean_center(xs):\n    # your code here\n    pass\n",
            "tests": [
                {"call": "mean_center([1,2,3]) == [-1.0,0.0,1.0]", "expected": "centered around mean"},
                {"call": "mean_center([5,5]) == [0.0,0.0]", "expected": "constant -> zeros", "hidden": True},
            ],
        },
        {
            "topic": "Explained Variance", "title": "Explained Variance Ratio", "difficulty": "Medium",
            "description": "After PCA, each component explains a fraction of the total variance. Given a list of component variances, implement `explained_variance_ratio(variances)` returning each variance divided by the total.",
            "examples": [{"input": "[3, 1]", "output": "[0.75, 0.25]"}],
            "constraints": ["Total variance > 0."],
            "entry": "explained_variance_ratio",
            "starter": "def explained_variance_ratio(variances):\n    # your code here\n    pass\n",
            "tests": [
                {"call": "explained_variance_ratio([3,1]) == [0.75,0.25]", "expected": "ratios sum to 1"},
                {"call": "abs(sum(explained_variance_ratio([5,3,2])) - 1.0) < 1e-9", "expected": "always sums to 1", "hidden": True},
            ],
        },
    ],
    "08": [
        {
            "topic": "Distances", "title": "Euclidean Distance", "difficulty": "Easy",
            "description": "K-Means assigns points to the nearest centroid by **Euclidean distance**:\n\n$$d(a, b) = \\sqrt{\\sum_i (a_i - b_i)^2}$$\n\nImplement `euclidean(a, b)`.",
            "examples": [{"input": "[0,0], [3,4]", "output": "5.0"}],
            "constraints": ["a and b equal length."],
            "entry": "euclidean",
            "starter": "import math\n\ndef euclidean(a, b):\n    # your code here\n    pass\n",
            "tests": [
                {"call": "abs(euclidean([0,0],[3,4]) - 5.0) < 1e-9", "expected": "3-4-5 triangle"},
                {"call": "abs(euclidean([1,1,1],[1,1,1])) < 1e-9", "expected": "same point -> 0", "hidden": True},
            ],
        },
        {
            "topic": "K-Means", "title": "Nearest Centroid", "difficulty": "Medium",
            "description": "Implement `nearest_centroid(point, centroids)` returning the **index** of the closest centroid (Euclidean). On a tie, return the lowest index.",
            "examples": [{"input": "point=[1,1], centroids=[[0,0],[2,2]]", "output": "0", "explanation": "equidistant -> lowest index"}],
            "constraints": ["At least one centroid; matching dimensions."],
            "hints": ["Reuse the Euclidean distance; track the argmin."],
            "entry": "nearest_centroid",
            "starter": "import math\n\ndef nearest_centroid(point, centroids):\n    # your code here\n    pass\n",
            "tests": [
                {"call": "nearest_centroid([1,1],[[0,0],[2,2]]) == 0", "expected": "tie -> index 0"},
                {"call": "nearest_centroid([9,9],[[0,0],[10,10]]) == 1", "expected": "closest is index 1"},
                {"call": "nearest_centroid([0,5],[[0,0],[0,4],[0,10]]) == 1", "expected": "general", "hidden": True},
            ],
        },
    ],
    "09": [
        {
            "topic": "Threshold Logic Unit", "title": "Step Activation", "difficulty": "Easy",
            "description": "The classic perceptron uses the **Heaviside step** function: return `1` if $z \\ge 0$ else `0`. Implement `step(z)`.",
            "examples": [{"input": "0.5", "output": "1"}, {"input": "-0.1", "output": "0"}],
            "constraints": [],
            "entry": "step",
            "starter": "def step(z):\n    # your code here\n    pass\n",
            "tests": [
                {"call": "step(0.5) == 1", "expected": "positive -> 1"},
                {"call": "step(0) == 1", "expected": "z=0 -> 1"},
                {"call": "step(-3) == 0", "expected": "negative -> 0", "hidden": True},
            ],
        },
        {
            "topic": "Perceptron", "title": "Perceptron Prediction", "difficulty": "Medium",
            "description": "A perceptron computes $\\text{step}(w \\cdot x + b)$. Implement `perceptron(weights, bias, x)` returning 0 or 1.",
            "examples": [{"input": "w=[1,1], b=-1.5, x=[1,1]", "output": "1", "explanation": "1+1-1.5=0.5 >= 0"}],
            "constraints": ["weights and x equal length."],
            "hints": ["Dot product plus bias, then step."],
            "entry": "perceptron",
            "starter": "def perceptron(weights, bias, x):\n    # your code here\n    pass\n",
            "tests": [
                {"call": "perceptron([1,1],-1.5,[1,1]) == 1", "expected": "AND of (1,1)"},
                {"call": "perceptron([1,1],-1.5,[1,0]) == 0", "expected": "AND of (1,0)"},
                {"call": "perceptron([1,1],-0.5,[0,1]) == 1", "expected": "OR-like", "hidden": True},
            ],
        },
    ],
    "10": [
        {
            "topic": "Activations", "title": "ReLU", "difficulty": "Easy",
            "description": "The **ReLU** activation: $\\text{ReLU}(x) = \\max(0, x)$, applied element-wise. Implement `relu(xs)` returning a new list.",
            "examples": [{"input": "[-2, 0, 3]", "output": "[0, 0, 3]"}],
            "constraints": [],
            "entry": "relu",
            "starter": "def relu(xs):\n    # your code here\n    pass\n",
            "tests": [
                {"call": "relu([-2,0,3]) == [0,0,3]", "expected": "clamps negatives"},
                {"call": "relu([-1.5,2.5]) == [0,2.5]", "expected": "floats", "hidden": True},
            ],
        },
        {
            "topic": "Activations", "title": "Softmax", "difficulty": "Medium",
            "description": "The output layer of a classifier uses **softmax**:\n\n$$\\text{softmax}(x)_i = \\frac{e^{x_i}}{\\sum_j e^{x_j}}$$\n\nImplement `softmax(xs)` returning a probability list that sums to 1. Subtract the max for numerical stability.",
            "examples": [{"input": "[0, 0]", "output": "[0.5, 0.5]"}],
            "constraints": ["xs non-empty."],
            "hints": ["Shift by max(xs) before exponentiating."],
            "entry": "softmax",
            "starter": "import math\n\ndef softmax(xs):\n    # your code here\n    pass\n",
            "tests": [
                {"call": "softmax([0,0]) == [0.5,0.5]", "expected": "equal logits"},
                {"call": "abs(sum(softmax([1,2,3])) - 1.0) < 1e-9", "expected": "sums to 1"},
                {"call": "softmax([5,5,5]).count(softmax([5,5,5])[0]) == 3", "expected": "uniform", "hidden": True},
            ],
        },
    ],
    "11": [
        {
            "topic": "Normalization", "title": "Standardize (Batch Norm)", "difficulty": "Medium",
            "description": "Batch Normalization standardizes activations to zero mean and unit variance:\n\n$$\\hat{x}_i = \\frac{x_i - \\mu}{\\sqrt{\\sigma^2 + \\epsilon}}$$\n\nImplement `standardize(xs, eps=1e-5)` using the population variance.",
            "examples": [{"input": "[1, 2, 3]", "output": "~[-1.22, 0, 1.22]"}],
            "constraints": ["xs non-empty."],
            "hints": ["mean, then population variance, then normalize."],
            "entry": "standardize",
            "starter": "import math\n\ndef standardize(xs, eps=1e-5):\n    # your code here\n    pass\n",
            "tests": [
                {"call": "abs(sum(standardize([1,2,3]))) < 1e-3", "expected": "mean of output ~ 0"},
                {"call": "standardize([5,5]) == standardize([5,5])", "expected": "deterministic / no crash on zero variance", "hidden": True},
            ],
        },
        {
            "topic": "Learning Rate", "title": "Exponential LR Decay", "difficulty": "Easy",
            "description": "A common schedule decays the learning rate exponentially:\n\n$$\\eta(t) = \\eta_0 \\, e^{-k t}$$\n\nImplement `decay_lr(lr0, k, t)`.",
            "examples": [{"input": "lr0=0.1, k=0, t=5", "output": "0.1", "explanation": "k=0 -> no decay"}],
            "constraints": [],
            "entry": "decay_lr",
            "starter": "import math\n\ndef decay_lr(lr0, k, t):\n    # your code here\n    pass\n",
            "tests": [
                {"call": "abs(decay_lr(0.1,0,5) - 0.1) < 1e-9", "expected": "k=0 keeps lr"},
                {"call": "decay_lr(0.1,0.5,10) < 0.1", "expected": "decays over time"},
                {"call": "abs(decay_lr(1.0, math.log(2), 1) - 0.5) < 1e-9", "expected": "halves at t=1", "hidden": True},
            ],
        },
    ],
    "12": [
        {
            "topic": "Convolution", "title": "1D Valid Convolution", "difficulty": "Medium",
            "description": "A 1D **cross-correlation** (what CNNs call convolution) with `valid` padding slides the kernel over the signal:\n\n$$y_i = \\sum_{j} x_{i+j}\\,k_j$$\n\nImplement `conv1d(signal, kernel)`. Output length is `len(signal) - len(kernel) + 1`.",
            "examples": [{"input": "signal=[1,2,3,4], kernel=[1,0]", "output": "[1,2,3]"}],
            "constraints": ["len(kernel) <= len(signal)."],
            "entry": "conv1d",
            "starter": "def conv1d(signal, kernel):\n    # your code here\n    pass\n",
            "tests": [
                {"call": "conv1d([1,2,3,4],[1,0]) == [1,2,3]", "expected": "identity-ish kernel"},
                {"call": "conv1d([1,2,3],[1,1]) == [3,5]", "expected": "sum of pairs"},
                {"call": "conv1d([1,2,3,4,5],[1,1,1]) == [6,9,12]", "expected": "windowed sums", "hidden": True},
            ],
        },
        {
            "topic": "Pooling", "title": "Output Size Formula", "difficulty": "Easy",
            "description": "The spatial size of a conv/pool output is:\n\n$$\\left\\lfloor \\frac{n - k + 2p}{s} \\right\\rfloor + 1$$\n\nImplement `out_size(n, k, s, p)` (n=input, k=kernel, s=stride, p=padding).",
            "examples": [{"input": "n=28, k=3, s=1, p=0", "output": "26"}, {"input": "n=28, k=2, s=2, p=0", "output": "14"}],
            "constraints": ["s >= 1."],
            "entry": "out_size",
            "starter": "def out_size(n, k, s, p):\n    # your code here\n    pass\n",
            "tests": [
                {"call": "out_size(28,3,1,0) == 26", "expected": "valid conv"},
                {"call": "out_size(28,2,2,0) == 14", "expected": "2x pooling"},
                {"call": "out_size(32,5,1,2) == 32", "expected": "same padding", "hidden": True},
            ],
        },
    ],
    "13": [
        {
            "topic": "Forecasting", "title": "Naive Forecast", "difficulty": "Easy",
            "description": "The **naive forecast** predicts the next value equals the last observed value. Given a series, implement `naive_forecast(series)` returning the prediction for the next step.",
            "examples": [{"input": "[3, 5, 8]", "output": "8"}],
            "constraints": ["series non-empty."],
            "entry": "naive_forecast",
            "starter": "def naive_forecast(series):\n    # your code here\n    pass\n",
            "tests": [
                {"call": "naive_forecast([3,5,8]) == 8", "expected": "returns last value"},
                {"call": "naive_forecast([42]) == 42", "expected": "single element", "hidden": True},
            ],
        },
        {
            "topic": "Windowing", "title": "Sliding Windows", "difficulty": "Medium",
            "description": "RNN training data is built from **sliding windows**. Implement `windows(series, size)` returning all consecutive sub-lists of length `size` (step 1).",
            "examples": [{"input": "series=[1,2,3,4], size=2", "output": "[[1,2],[2,3],[3,4]]"}],
            "constraints": ["1 <= size <= len(series)."],
            "entry": "windows",
            "starter": "def windows(series, size):\n    # your code here\n    pass\n",
            "tests": [
                {"call": "windows([1,2,3,4],2) == [[1,2],[2,3],[3,4]]", "expected": "size-2 windows"},
                {"call": "windows([1,2,3],3) == [[1,2,3]]", "expected": "whole series", "hidden": True},
            ],
        },
    ],
    "14": [
        {
            "topic": "Text Vectorization", "title": "Character Vocabulary", "difficulty": "Medium",
            "description": "Char-level models map each unique character to an integer id. Implement `char_vocab(text)` returning a dict mapping each distinct character to an index, assigned in **sorted** order starting at 0.",
            "examples": [{"input": "'banana'", "output": "{'a':0,'b':1,'n':2}"}],
            "constraints": ["text may be empty."],
            "entry": "char_vocab",
            "starter": "def char_vocab(text):\n    # your code here\n    pass\n",
            "tests": [
                {"call": "char_vocab('banana') == {'a':0,'b':1,'n':2}", "expected": "sorted unique chars"},
                {"call": "char_vocab('') == {}", "expected": "empty text", "hidden": True},
            ],
        },
        {
            "topic": "Text Vectorization", "title": "Bag of Words", "difficulty": "Medium",
            "description": "Implement `bag_of_words(tokens, vocab)` returning a count vector: for each word in `vocab` (a list), the number of times it appears in `tokens`.",
            "examples": [{"input": "tokens=['a','b','a'], vocab=['a','b','c']", "output": "[2,1,0]"}],
            "constraints": [],
            "entry": "bag_of_words",
            "starter": "def bag_of_words(tokens, vocab):\n    # your code here\n    pass\n",
            "tests": [
                {"call": "bag_of_words(['a','b','a'],['a','b','c']) == [2,1,0]", "expected": "counts per vocab word"},
                {"call": "bag_of_words([],['a']) == [0]", "expected": "no tokens", "hidden": True},
            ],
        },
    ],
    "15": [
        {
            "topic": "Attention", "title": "Scaled Dot-Product Scores", "difficulty": "Medium",
            "description": "Self-attention scores a query against keys with a scaled dot product:\n\n$$\\text{score}(q, k) = \\frac{q \\cdot k}{\\sqrt{d}}$$\n\nImplement `attention_scores(q, keys)` where `d = len(q)`, returning one score per key.",
            "examples": [{"input": "q=[1,0], keys=[[1,0],[0,1]]", "output": "[0.707, 0.0]"}],
            "constraints": ["All vectors length d >= 1."],
            "hints": ["Dot product divided by sqrt(d)."],
            "entry": "attention_scores",
            "starter": "import math\n\ndef attention_scores(q, keys):\n    # your code here\n    pass\n",
            "tests": [
                {"call": "abs(attention_scores([1,0],[[1,0],[0,1]])[0] - 1/math.sqrt(2)) < 1e-9", "expected": "aligned key"},
                {"call": "abs(attention_scores([1,0],[[1,0],[0,1]])[1]) < 1e-9", "expected": "orthogonal key -> 0", "hidden": True},
            ],
        },
        {
            "topic": "Attention", "title": "Softmax", "difficulty": "Easy",
            "description": "Attention weights come from a **softmax** over the scores:\n\n$$\\text{softmax}(x)_i = \\frac{e^{x_i}}{\\sum_j e^{x_j}}$$\n\nImplement `softmax(xs)` (subtract the max for stability).",
            "examples": [{"input": "[0, 0]", "output": "[0.5, 0.5]"}],
            "constraints": ["xs non-empty."],
            "entry": "softmax",
            "starter": "import math\n\ndef softmax(xs):\n    # your code here\n    pass\n",
            "tests": [
                {"call": "softmax([0,0]) == [0.5,0.5]", "expected": "equal scores"},
                {"call": "abs(sum(softmax([2,1,0])) - 1.0) < 1e-9", "expected": "sums to 1", "hidden": True},
            ],
        },
    ],
    "16": [
        {
            "topic": "Patch Embedding", "title": "Patch Count", "difficulty": "Easy",
            "description": "A Vision Transformer splits an image into non-overlapping patches. For a square image of side `img` and patch side `patch`, implement `num_patches(img, patch)` returning the total number of patches $\\left(\\frac{img}{patch}\\right)^2$.",
            "examples": [{"input": "img=224, patch=16", "output": "196"}],
            "constraints": ["patch divides img."],
            "entry": "num_patches",
            "starter": "def num_patches(img, patch):\n    # your code here\n    pass\n",
            "tests": [
                {"call": "num_patches(224,16) == 196", "expected": "14x14 patches"},
                {"call": "num_patches(32,8) == 16", "expected": "4x4 patches", "hidden": True},
            ],
        },
        {
            "topic": "Patch Embedding", "title": "Patchify a Sequence", "difficulty": "Medium",
            "description": "Implement `patchify(seq, patch)` splitting a 1D sequence into consecutive non-overlapping patches of length `patch`. Assume `len(seq)` is divisible by `patch`.",
            "examples": [{"input": "seq=[1,2,3,4], patch=2", "output": "[[1,2],[3,4]]"}],
            "constraints": ["len(seq) % patch == 0."],
            "entry": "patchify",
            "starter": "def patchify(seq, patch):\n    # your code here\n    pass\n",
            "tests": [
                {"call": "patchify([1,2,3,4],2) == [[1,2],[3,4]]", "expected": "two patches"},
                {"call": "patchify([1,2,3,4,5,6],3) == [[1,2,3],[4,5,6]]", "expected": "patch size 3", "hidden": True},
            ],
        },
    ],
    "17": [
        {
            "topic": "Quantization", "title": "Linear Quantize", "difficulty": "Medium",
            "description": "Int8 quantization maps a float to an integer:\n\n$$q = \\text{round}\\!\\left(\\frac{x}{s}\\right) + z$$\n\nImplement `quantize(x, scale, zero_point)` clamped to the int8 range $[-128, 127]$.",
            "examples": [{"input": "x=0.5, scale=0.1, zero_point=0", "output": "5"}],
            "constraints": ["scale > 0."],
            "hints": ["round, add zero_point, then clamp."],
            "entry": "quantize",
            "starter": "def quantize(x, scale, zero_point):\n    # your code here\n    pass\n",
            "tests": [
                {"call": "quantize(0.5,0.1,0) == 5", "expected": "0.5/0.1 = 5"},
                {"call": "quantize(1000,0.1,0) == 127", "expected": "clamps to 127"},
                {"call": "quantize(-1000,0.1,0) == -128", "expected": "clamps to -128", "hidden": True},
            ],
        },
        {
            "topic": "Quantization", "title": "Dequantize", "difficulty": "Easy",
            "description": "The inverse mapping recovers an approximate float:\n\n$$x \\approx (q - z)\\,s$$\n\nImplement `dequantize(q, scale, zero_point)`.",
            "examples": [{"input": "q=5, scale=0.1, zero_point=0", "output": "0.5"}],
            "constraints": [],
            "entry": "dequantize",
            "starter": "def dequantize(q, scale, zero_point):\n    # your code here\n    pass\n",
            "tests": [
                {"call": "abs(dequantize(5,0.1,0) - 0.5) < 1e-9", "expected": "5*0.1"},
                {"call": "abs(dequantize(10,0.5,2) - 4.0) < 1e-9", "expected": "with zero point", "hidden": True},
            ],
        },
    ],
    "18": [
        {
            "topic": "Reconstruction", "title": "Reconstruction Error", "difficulty": "Easy",
            "description": "An autoencoder is trained to minimize the **reconstruction error** between input and output:\n\n$$\\frac{1}{n}\\sum_i (x_i - \\hat{x}_i)^2$$\n\nImplement `recon_error(x, x_hat)`.",
            "examples": [{"input": "[1,2], [1,2]", "output": "0.0"}, {"input": "[1,2], [2,2]", "output": "0.5"}],
            "constraints": ["Equal length, non-empty."],
            "entry": "recon_error",
            "starter": "def recon_error(x, x_hat):\n    # your code here\n    pass\n",
            "tests": [
                {"call": "abs(recon_error([1,2],[1,2])) < 1e-9", "expected": "perfect reconstruction"},
                {"call": "abs(recon_error([1,2],[2,2]) - 0.5) < 1e-9", "expected": "(1+0)/2", "hidden": True},
            ],
        },
        {
            "topic": "Latent Space", "title": "Latent Interpolation", "difficulty": "Medium",
            "description": "GANs/autoencoders interpolate between two latent vectors:\n\n$$z = (1-t)\\,a + t\\,b$$\n\nImplement `interpolate(a, b, t)` returning the blended vector.",
            "examples": [{"input": "a=[0,0], b=[10,20], t=0.5", "output": "[5.0, 10.0]"}],
            "constraints": ["a, b equal length; 0 <= t <= 1."],
            "entry": "interpolate",
            "starter": "def interpolate(a, b, t):\n    # your code here\n    pass\n",
            "tests": [
                {"call": "interpolate([0,0],[10,20],0.5) == [5.0,10.0]", "expected": "midpoint"},
                {"call": "interpolate([1,2],[3,4],0) == [1,2]", "expected": "t=0 -> a"},
                {"call": "interpolate([1,2],[3,4],1) == [3,4]", "expected": "t=1 -> b", "hidden": True},
            ],
        },
    ],
    "19": [
        {
            "topic": "Returns", "title": "Discounted Return", "difficulty": "Medium",
            "description": "The **discounted return** of a reward sequence is:\n\n$$G = \\sum_{t=0}^{T-1} \\gamma^{t} r_t$$\n\nImplement `discounted_return(rewards, gamma)`.",
            "examples": [{"input": "rewards=[1,1,1], gamma=0.5", "output": "1.75", "explanation": "1 + 0.5 + 0.25"}],
            "constraints": ["0 <= gamma <= 1."],
            "entry": "discounted_return",
            "starter": "def discounted_return(rewards, gamma):\n    # your code here\n    pass\n",
            "tests": [
                {"call": "abs(discounted_return([1,1,1],0.5) - 1.75) < 1e-9", "expected": "1 + 0.5 + 0.25"},
                {"call": "abs(discounted_return([1,2,3],0) - 1.0) < 1e-9", "expected": "gamma 0 -> first reward", "hidden": True},
                {"call": "abs(discounted_return([1,1,1,1],1.0) - 4.0) < 1e-9", "expected": "gamma 1 -> sum"},
            ],
        },
        {
            "topic": "Q-Learning", "title": "Q-Learning Update", "difficulty": "Medium",
            "description": "The Q-Learning update rule:\n\n$$Q \\leftarrow Q + \\alpha\\left(r + \\gamma \\max_{a'} Q' - Q\\right)$$\n\nImplement `q_update(q, reward, gamma, max_next, alpha)`.",
            "examples": [{"input": "q=0, reward=1, gamma=0.9, max_next=10, alpha=0.5", "output": "5.0"}],
            "constraints": ["0 <= gamma, alpha <= 1."],
            "entry": "q_update",
            "starter": "def q_update(q, reward, gamma, max_next, alpha):\n    # your code here\n    pass\n",
            "tests": [
                {"call": "abs(q_update(0,1,0.9,10,0.5) - 5.0) < 1e-9", "expected": "0 + 0.5*(1+9-0)"},
                {"call": "abs(q_update(5,0,0.0,0,1.0) - 0.0) < 1e-9", "expected": "full update to target", "hidden": True},
            ],
        },
    ],
}


# Additional problems per chapter, merged with CH above.
EXTRA = {
    "04": [
        {
            "topic": "Evaluation", "title": "R² Score", "difficulty": "Medium",
            "description": "The **coefficient of determination** measures how much variance the model explains:\n\n$$R^2 = 1 - \\frac{\\sum_i (y_i - \\hat{y}_i)^2}{\\sum_i (y_i - \\bar{y})^2}$$\n\nImplement `r2_score(y_true, y_pred)`.",
            "examples": [{"input": "[1,2,3], [1,2,3]", "output": "1.0"}, {"input": "[1,2,3], [2,2,2]", "output": "0.0", "explanation": "predicting the mean -> 0"}],
            "constraints": ["Variance of y_true > 0."],
            "entry": "r2_score",
            "starter": "def r2_score(y_true, y_pred):\n    # your code here\n    pass\n",
            "tests": [
                {"call": "abs(r2_score([1,2,3],[1,2,3]) - 1.0) < 1e-9", "expected": "perfect fit -> 1"},
                {"call": "abs(r2_score([1,2,3],[2,2,2]) - 0.0) < 1e-9", "expected": "mean predictor -> 0"},
                {"call": "r2_score([1,2,3],[3,2,1]) < 0", "expected": "worse than mean -> negative", "hidden": True},
            ],
        },
        {
            "topic": "Regularization", "title": "Ridge Penalty", "difficulty": "Easy",
            "description": "Ridge (L2) regression adds a penalty on the weights:\n\n$$\\alpha \\sum_{i} w_i^2$$\n\nImplement `ridge_penalty(weights, alpha)`.",
            "examples": [{"input": "weights=[3,4], alpha=0.5", "output": "12.5"}],
            "constraints": ["alpha >= 0."],
            "entry": "ridge_penalty",
            "starter": "def ridge_penalty(weights, alpha):\n    # your code here\n    pass\n",
            "tests": [
                {"call": "abs(ridge_penalty([3,4],0.5) - 12.5) < 1e-9", "expected": "0.5*(9+16)"},
                {"call": "ridge_penalty([1,2,3],0) == 0", "expected": "alpha 0 -> no penalty", "hidden": True},
            ],
        },
    ],
    "05": [
        {
            "topic": "Choosing a Split", "title": "Weighted Gini of a Split", "difficulty": "Hard",
            "description": "CART picks the split minimizing the **weighted** Gini impurity of the two child nodes:\n\n$$G = \\frac{n_L}{n}G_L + \\frac{n_R}{n}G_R$$\n\nGiven the class counts of the left and right children, implement `weighted_gini(left, right)`.",
            "examples": [{"input": "left=[3,0], right=[1,1]", "output": "0.2", "explanation": "(3/5)*0 + (2/5)*0.5"}],
            "constraints": ["Total samples > 0."],
            "hints": ["Compute each child's Gini, weight by its sample count."],
            "entry": "weighted_gini",
            "starter": "def weighted_gini(left, right):\n    # your code here\n    pass\n",
            "tests": [
                {"call": "abs(weighted_gini([3,0],[1,1]) - 0.2) < 1e-9", "expected": "pure left, mixed right"},
                {"call": "abs(weighted_gini([5,0],[0,5]) - 0.0) < 1e-9", "expected": "perfect split -> 0", "hidden": True},
            ],
        },
        {
            "topic": "Choosing a Split", "title": "Information Gain", "difficulty": "Hard",
            "description": "Using entropy, the **information gain** of a split is the parent entropy minus the weighted child entropies:\n\n$$IG = H(\\text{parent}) - \\sum_c \\frac{n_c}{n} H(c)$$\n\nImplement `information_gain(parent, children)` where `children` is a list of class-count lists.",
            "examples": [{"input": "parent=[2,2], children=[[2,0],[0,2]]", "output": "1.0", "explanation": "splits a 1-bit node into two pure nodes"}],
            "constraints": ["Children counts sum to the parent counts."],
            "entry": "information_gain",
            "starter": "import math\n\ndef information_gain(parent, children):\n    # your code here\n    pass\n",
            "tests": [
                {"call": "abs(information_gain([2,2],[[2,0],[0,2]]) - 1.0) < 1e-9", "expected": "pure split -> 1 bit"},
                {"call": "abs(information_gain([2,2],[[1,1],[1,1]]) - 0.0) < 1e-9", "expected": "useless split -> 0", "hidden": True},
            ],
        },
    ],
    "06": [
        {
            "topic": "Voting", "title": "Weighted Majority Vote", "difficulty": "Medium",
            "description": "Some ensembles weight each classifier's vote. Given parallel lists of `votes` (labels) and `weights`, implement `weighted_vote(votes, weights)` returning the label with the greatest total weight (ties -> smallest label).",
            "examples": [{"input": "votes=[0,1,0], weights=[0.2,0.6,0.3]", "output": "1", "explanation": "0 -> 0.5, 1 -> 0.6"}],
            "constraints": ["Lists equal length, non-empty."],
            "entry": "weighted_vote",
            "starter": "def weighted_vote(votes, weights):\n    # your code here\n    pass\n",
            "tests": [
                {"call": "weighted_vote([0,1,0],[0.2,0.6,0.3]) == 1", "expected": "weighted winner"},
                {"call": "weighted_vote([0,1],[0.5,0.5]) == 0", "expected": "tie -> smallest", "hidden": True},
            ],
        },
    ],
    "07": [
        {
            "topic": "Variance", "title": "Population Variance", "difficulty": "Easy",
            "description": "PCA ranks directions by variance. Implement `variance(xs)` using the **population** variance:\n\n$$\\sigma^2 = \\frac{1}{n}\\sum_i (x_i - \\bar{x})^2$$",
            "examples": [{"input": "[1,2,3]", "output": "0.666..."}],
            "constraints": ["xs non-empty."],
            "entry": "variance",
            "starter": "def variance(xs):\n    # your code here\n    pass\n",
            "tests": [
                {"call": "abs(variance([1,2,3]) - 2/3) < 1e-9", "expected": "spread of 1,2,3"},
                {"call": "variance([5,5,5]) == 0", "expected": "constant -> 0", "hidden": True},
            ],
        },
        {
            "topic": "Choosing Dimensions", "title": "Components for Variance", "difficulty": "Medium",
            "description": "You often keep enough components to preserve a target fraction of variance. Given the per-component `ratios` (descending) and a `threshold`, implement `n_components(ratios, threshold)` returning the smallest number of components whose cumulative ratio is `>= threshold`.",
            "examples": [{"input": "ratios=[0.5,0.3,0.2], threshold=0.7", "output": "2", "explanation": "0.5 then 0.8"}],
            "constraints": ["Ratios sum to ~1; 0 < threshold <= 1."],
            "entry": "n_components",
            "starter": "def n_components(ratios, threshold):\n    # your code here\n    pass\n",
            "tests": [
                {"call": "n_components([0.5,0.3,0.2],0.7) == 2", "expected": "need 2 components"},
                {"call": "n_components([0.5,0.3,0.2],0.5) == 1", "expected": "1 is enough"},
                {"call": "n_components([0.5,0.3,0.2],1.0) == 3", "expected": "need all", "hidden": True},
            ],
        },
    ],
    "08": [
        {
            "topic": "K-Means", "title": "Assign Clusters", "difficulty": "Medium",
            "description": "The assignment step labels every point with its nearest centroid. Implement `assign_clusters(points, centroids)` returning a list of centroid indices (Euclidean, ties -> lowest index).",
            "examples": [{"input": "points=[[0,0],[9,9]], centroids=[[0,0],[10,10]]", "output": "[0, 1]"}],
            "constraints": ["At least one centroid."],
            "entry": "assign_clusters",
            "starter": "import math\n\ndef assign_clusters(points, centroids):\n    # your code here\n    pass\n",
            "tests": [
                {"call": "assign_clusters([[0,0],[9,9]],[[0,0],[10,10]]) == [0,1]", "expected": "each point to nearest"},
                {"call": "assign_clusters([[5,5]],[[0,0],[10,10]]) == [0]", "expected": "tie -> index 0", "hidden": True},
            ],
        },
        {
            "topic": "K-Means", "title": "Update Centroid", "difficulty": "Easy",
            "description": "The update step moves each centroid to the **mean** of its assigned points. Implement `centroid(points)` returning the component-wise mean vector.",
            "examples": [{"input": "[[0,0],[2,2],[4,4]]", "output": "[2.0, 2.0]"}],
            "constraints": ["points non-empty; equal dimensions."],
            "entry": "centroid",
            "starter": "def centroid(points):\n    # your code here\n    pass\n",
            "tests": [
                {"call": "centroid([[0,0],[2,2],[4,4]]) == [2.0,2.0]", "expected": "mean point"},
                {"call": "centroid([[1,2,3]]) == [1,2,3]", "expected": "single point", "hidden": True},
            ],
        },
    ],
    "09": [
        {
            "topic": "Forward Pass", "title": "Dense Layer Forward", "difficulty": "Medium",
            "description": "A fully-connected layer computes, for each neuron $j$: $z_j = w_j \\cdot x + b_j$. Implement `dense(W, b, x)` where `W` is a list of weight rows (one per neuron). Return the list of pre-activations.",
            "examples": [{"input": "W=[[1,0],[0,1]], b=[0,0], x=[2,3]", "output": "[2, 3]"}],
            "constraints": ["len(W) == len(b); each row length == len(x)."],
            "entry": "dense",
            "starter": "def dense(W, b, x):\n    # your code here\n    pass\n",
            "tests": [
                {"call": "dense([[1,0],[0,1]],[0,0],[2,3]) == [2,3]", "expected": "identity weights"},
                {"call": "dense([[1,1]],[1],[2,3]) == [6]", "expected": "2+3+1", "hidden": True},
            ],
        },
    ],
    "10": [
        {
            "topic": "Activations", "title": "Leaky ReLU", "difficulty": "Easy",
            "description": "**Leaky ReLU** lets a small gradient through for negatives: $f(x)=x$ if $x>0$ else $\\alpha x$. Implement `leaky_relu(xs, alpha=0.01)` element-wise.",
            "examples": [{"input": "[-1, 2]", "output": "[-0.01, 2]"}],
            "constraints": [],
            "entry": "leaky_relu",
            "starter": "def leaky_relu(xs, alpha=0.01):\n    # your code here\n    pass\n",
            "tests": [
                {"call": "[round(v,4) for v in leaky_relu([-1,2])] == [-0.01,2]", "expected": "leaks negatives"},
                {"call": "leaky_relu([0,5]) == [0,5]", "expected": "positives unchanged", "hidden": True},
            ],
        },
        {
            "topic": "Losses", "title": "Binary Cross-Entropy", "difficulty": "Medium",
            "description": "Binary classifiers minimize **log loss** for one example:\n\n$$L = -\\left[y\\log p + (1-y)\\log(1-p)\\right]$$\n\nImplement `bce(y, p)` (natural log).",
            "examples": [{"input": "y=1, p=0.5", "output": "0.693..."}],
            "constraints": ["0 < p < 1; y in {0,1}."],
            "entry": "bce",
            "starter": "import math\n\ndef bce(y, p):\n    # your code here\n    pass\n",
            "tests": [
                {"call": "abs(bce(1,0.5) - math.log(2)) < 1e-9", "expected": "uncertain -> ln 2"},
                {"call": "bce(1,0.999) < 0.01", "expected": "confident & correct -> ~0", "hidden": True},
            ],
        },
    ],
    "11": [
        {
            "topic": "Gradient Clipping", "title": "Clip by Norm", "difficulty": "Medium",
            "description": "To tame exploding gradients you rescale a vector so its L2 norm never exceeds `max_norm`. Implement `clip_by_norm(vec, max_norm)` (leave it unchanged if already within the limit).",
            "examples": [{"input": "vec=[3,4], max_norm=2.5", "output": "[1.5, 2.0]", "explanation": "norm 5 scaled to 2.5"}],
            "constraints": ["max_norm > 0."],
            "hints": ["Scale by max_norm / norm only when norm > max_norm."],
            "entry": "clip_by_norm",
            "starter": "import math\n\ndef clip_by_norm(vec, max_norm):\n    # your code here\n    pass\n",
            "tests": [
                {"call": "[round(v,4) for v in clip_by_norm([3,4],2.5)] == [1.5,2.0]", "expected": "rescaled to limit"},
                {"call": "clip_by_norm([3,4],10) == [3,4]", "expected": "within limit -> unchanged", "hidden": True},
            ],
        },
        {
            "topic": "Initialization", "title": "He Initialization Scale", "difficulty": "Easy",
            "description": "He initialization draws weights with standard deviation $\\sqrt{2 / n_{\\text{in}}}$. Implement `he_std(fan_in)`.",
            "examples": [{"input": "2", "output": "1.0"}],
            "constraints": ["fan_in > 0."],
            "entry": "he_std",
            "starter": "import math\n\ndef he_std(fan_in):\n    # your code here\n    pass\n",
            "tests": [
                {"call": "abs(he_std(2) - 1.0) < 1e-9", "expected": "sqrt(2/2)"},
                {"call": "abs(he_std(8) - 0.5) < 1e-9", "expected": "sqrt(2/8)", "hidden": True},
            ],
        },
    ],
    "12": [
        {
            "topic": "Pooling", "title": "1D Max Pooling", "difficulty": "Medium",
            "description": "Max pooling downsamples by taking the max of each non-overlapping window. Implement `max_pool1d(xs, size)` (assume `len(xs)` divisible by `size`).",
            "examples": [{"input": "xs=[1,3,2,5], size=2", "output": "[3, 5]"}],
            "constraints": ["len(xs) % size == 0."],
            "entry": "max_pool1d",
            "starter": "def max_pool1d(xs, size):\n    # your code here\n    pass\n",
            "tests": [
                {"call": "max_pool1d([1,3,2,5],2) == [3,5]", "expected": "max per window"},
                {"call": "max_pool1d([4,1,2,8,5,0],3) == [4,8]", "expected": "window size 3", "hidden": True},
            ],
        },
        {
            "topic": "Architecture", "title": "Conv Layer Parameters", "difficulty": "Easy",
            "description": "A conv layer has $\\text{filters}\\times(k\\cdot c + 1)$ parameters (weights + one bias each). Implement `conv_params(filters, k, channels)`.",
            "examples": [{"input": "filters=32, k=3, channels=3", "output": "320", "explanation": "32*(9+1)"}],
            "constraints": [],
            "entry": "conv_params",
            "starter": "def conv_params(filters, k, channels):\n    # your code here\n    pass\n",
            "tests": [
                {"call": "conv_params(32,3,3) == 320", "expected": "32*(3*3+1)"},
                {"call": "conv_params(1,1,1) == 2", "expected": "one weight + one bias", "hidden": True},
            ],
        },
    ],
    "13": [
        {
            "topic": "Smoothing", "title": "Moving Average", "difficulty": "Medium",
            "description": "A moving average smooths a series with a sliding window of width `w`. Implement `moving_average(xs, w)` returning the mean of each consecutive window.",
            "examples": [{"input": "xs=[1,2,3,4], w=2", "output": "[1.5, 2.5, 3.5]"}],
            "constraints": ["1 <= w <= len(xs)."],
            "entry": "moving_average",
            "starter": "def moving_average(xs, w):\n    # your code here\n    pass\n",
            "tests": [
                {"call": "moving_average([1,2,3,4],2) == [1.5,2.5,3.5]", "expected": "pairwise means"},
                {"call": "moving_average([2,4,6],3) == [4.0]", "expected": "single full window", "hidden": True},
            ],
        },
        {
            "topic": "Forecasting", "title": "Seasonal Naive", "difficulty": "Easy",
            "description": "Seasonal naive forecasting predicts the value from one season ago: $\\hat{y}_{t+1} = y_{t+1-p}$. Implement `seasonal_naive(series, period)` returning the next prediction.",
            "examples": [{"input": "series=[10,20,30,40], period=2", "output": "30"}],
            "constraints": ["len(series) >= period."],
            "entry": "seasonal_naive",
            "starter": "def seasonal_naive(series, period):\n    # your code here\n    pass\n",
            "tests": [
                {"call": "seasonal_naive([10,20,30,40],2) == 30", "expected": "value one period back"},
                {"call": "seasonal_naive([1,2,3],1) == 3", "expected": "period 1 = naive", "hidden": True},
            ],
        },
    ],
    "14": [
        {
            "topic": "Encoding", "title": "Encode Tokens", "difficulty": "Easy",
            "description": "Implement `encode(tokens, vocab)` mapping each token to its id via the `vocab` dict; unknown tokens map to `-1`.",
            "examples": [{"input": "tokens=['a','b','z'], vocab={'a':0,'b':1}", "output": "[0, 1, -1]"}],
            "constraints": [],
            "entry": "encode",
            "starter": "def encode(tokens, vocab):\n    # your code here\n    pass\n",
            "tests": [
                {"call": "encode(['a','b','z'],{'a':0,'b':1}) == [0,1,-1]", "expected": "unknown -> -1"},
                {"call": "encode([],{'a':0}) == []", "expected": "empty", "hidden": True},
            ],
        },
        {
            "topic": "Encoding", "title": "Pad / Truncate Sequence", "difficulty": "Medium",
            "description": "Models need fixed-length inputs. Implement `pad_sequence(seq, length, pad=0)` truncating if too long, or padding with `pad` on the right if too short.",
            "examples": [{"input": "seq=[1,2], length=4", "output": "[1,2,0,0]"}, {"input": "seq=[1,2,3,4,5], length=3", "output": "[1,2,3]"}],
            "constraints": ["length >= 0."],
            "entry": "pad_sequence",
            "starter": "def pad_sequence(seq, length, pad=0):\n    # your code here\n    pass\n",
            "tests": [
                {"call": "pad_sequence([1,2],4) == [1,2,0,0]", "expected": "pads right"},
                {"call": "pad_sequence([1,2,3,4,5],3) == [1,2,3]", "expected": "truncates"},
                {"call": "pad_sequence([1],3,9) == [1,9,9]", "expected": "custom pad value", "hidden": True},
            ],
        },
    ],
    "15": [
        {
            "topic": "Attention", "title": "Attention Output", "difficulty": "Medium",
            "description": "The attention output is the weight-averaged value vectors: $\\sum_i \\alpha_i v_i$. Implement `attention_output(weights, values)` where `values` is a list of vectors.",
            "examples": [{"input": "weights=[0.5,0.5], values=[[1,0],[0,1]]", "output": "[0.5, 0.5]"}],
            "constraints": ["len(weights) == len(values); weights sum to 1."],
            "entry": "attention_output",
            "starter": "def attention_output(weights, values):\n    # your code here\n    pass\n",
            "tests": [
                {"call": "attention_output([0.5,0.5],[[1,0],[0,1]]) == [0.5,0.5]", "expected": "even blend"},
                {"call": "attention_output([1,0],[[3,4],[0,0]]) == [3,4]", "expected": "all weight on first", "hidden": True},
            ],
        },
    ],
    "16": [
        {
            "topic": "Patch Embedding", "title": "Sequence Length with [CLS]", "difficulty": "Easy",
            "description": "A ViT prepends a learnable `[CLS]` token, so the transformer sees `num_patches + 1` tokens. Implement `seq_len(img, patch)`.",
            "examples": [{"input": "img=224, patch=16", "output": "197", "explanation": "196 patches + 1"}],
            "constraints": ["patch divides img."],
            "entry": "seq_len",
            "starter": "def seq_len(img, patch):\n    # your code here\n    pass\n",
            "tests": [
                {"call": "seq_len(224,16) == 197", "expected": "196 + CLS"},
                {"call": "seq_len(32,8) == 17", "expected": "16 + CLS", "hidden": True},
            ],
        },
        {
            "topic": "Patch Embedding", "title": "Flatten Patches", "difficulty": "Easy",
            "description": "Each patch is flattened before the linear projection. Implement `flatten_patches(patches)` concatenating a list of patch vectors into one flat list.",
            "examples": [{"input": "[[1,2],[3,4]]", "output": "[1,2,3,4]"}],
            "constraints": [],
            "entry": "flatten_patches",
            "starter": "def flatten_patches(patches):\n    # your code here\n    pass\n",
            "tests": [
                {"call": "flatten_patches([[1,2],[3,4]]) == [1,2,3,4]", "expected": "concatenated"},
                {"call": "flatten_patches([[5]]) == [5]", "expected": "single patch", "hidden": True},
            ],
        },
    ],
    "17": [
        {
            "topic": "Compression", "title": "Compression Ratio", "difficulty": "Easy",
            "description": "Quantizing from `orig_bits` to `quant_bits` shrinks the model. Implement `compression_ratio(orig_bits, quant_bits)` = orig / quant.",
            "examples": [{"input": "orig_bits=32, quant_bits=8", "output": "4.0"}],
            "constraints": ["quant_bits > 0."],
            "entry": "compression_ratio",
            "starter": "def compression_ratio(orig_bits, quant_bits):\n    # your code here\n    pass\n",
            "tests": [
                {"call": "abs(compression_ratio(32,8) - 4.0) < 1e-9", "expected": "fp32 -> int8"},
                {"call": "abs(compression_ratio(16,4) - 4.0) < 1e-9", "expected": "fp16 -> int4", "hidden": True},
            ],
        },
        {
            "topic": "Compression", "title": "Memory Saving %", "difficulty": "Easy",
            "description": "Implement `memory_saving(orig_bits, quant_bits)` returning the percentage of memory saved: $100\\,(1 - \\frac{\\text{quant}}{\\text{orig}})$.",
            "examples": [{"input": "orig_bits=32, quant_bits=8", "output": "75.0"}],
            "constraints": ["orig_bits > 0."],
            "entry": "memory_saving",
            "starter": "def memory_saving(orig_bits, quant_bits):\n    # your code here\n    pass\n",
            "tests": [
                {"call": "abs(memory_saving(32,8) - 75.0) < 1e-9", "expected": "saves 75%"},
                {"call": "abs(memory_saving(32,32) - 0.0) < 1e-9", "expected": "no quantization -> 0%", "hidden": True},
            ],
        },
    ],
    "18": [
        {
            "topic": "Reconstruction", "title": "L1 Reconstruction Error", "difficulty": "Easy",
            "description": "Some autoencoders use an **L1** reconstruction loss (mean absolute error): $\\frac{1}{n}\\sum_i |x_i - \\hat{x}_i|$. Implement `l1_recon(x, x_hat)`.",
            "examples": [{"input": "[1,2], [2,2]", "output": "0.5"}],
            "constraints": ["Equal length, non-empty."],
            "entry": "l1_recon",
            "starter": "def l1_recon(x, x_hat):\n    # your code here\n    pass\n",
            "tests": [
                {"call": "abs(l1_recon([1,2],[2,2]) - 0.5) < 1e-9", "expected": "(1+0)/2"},
                {"call": "abs(l1_recon([3,3],[3,3])) < 1e-9", "expected": "perfect -> 0", "hidden": True},
            ],
        },
    ],
    "19": [
        {
            "topic": "Policy", "title": "Greedy Action", "difficulty": "Easy",
            "description": "A greedy policy picks the action with the highest Q-value. Implement `greedy_action(values)` returning the index of the max (ties -> lowest index).",
            "examples": [{"input": "[0.1, 0.9, 0.3]", "output": "1"}],
            "constraints": ["values non-empty."],
            "entry": "greedy_action",
            "starter": "def greedy_action(values):\n    # your code here\n    pass\n",
            "tests": [
                {"call": "greedy_action([0.1,0.9,0.3]) == 1", "expected": "best action"},
                {"call": "greedy_action([5,5,1]) == 0", "expected": "tie -> lowest index", "hidden": True},
            ],
        },
        {
            "topic": "Temporal Difference", "title": "TD Error", "difficulty": "Medium",
            "description": "The **temporal-difference error** drives value updates:\n\n$$\\delta = r + \\gamma \\max_{a'} Q' - Q$$\n\nImplement `td_error(reward, gamma, max_next, q)`.",
            "examples": [{"input": "reward=1, gamma=0.9, max_next=10, q=0", "output": "10.0"}],
            "constraints": ["0 <= gamma <= 1."],
            "entry": "td_error",
            "starter": "def td_error(reward, gamma, max_next, q):\n    # your code here\n    pass\n",
            "tests": [
                {"call": "abs(td_error(1,0.9,10,0) - 10.0) < 1e-9", "expected": "1 + 9 - 0"},
                {"call": "abs(td_error(0,0.5,4,2) - 0.0) < 1e-9", "expected": "on-target -> 0", "hidden": True},
            ],
        },
    ],
}


# Round 2: additions verified against each chapter's actual equations.
EXTRA2 = {
    "04": [
        {
            "topic": "Linear Regression", "title": "Linear Model Prediction", "difficulty": "Easy",
            "description": "The linear regression prediction (Equation 4-2) is:\n\n$$\\hat{y} = \\theta_0 + \\theta_1 x_1 + \\dots + \\theta_n x_n$$\n\nImplement `predict(theta, x)` where `theta[0]` is the bias and `theta[1:]` the feature weights.",
            "examples": [{"input": "theta=[1,2,3], x=[10,20]", "output": "81", "explanation": "1 + 2*10 + 3*20"}],
            "constraints": ["len(theta) == len(x) + 1."],
            "entry": "predict",
            "starter": "def predict(theta, x):\n    # your code here\n    pass\n",
            "tests": [
                {"call": "predict([1,2,3],[10,20]) == 81", "expected": "bias + weighted features"},
                {"call": "predict([5],[]) == 5", "expected": "bias only", "hidden": True},
            ],
        },
        {
            "topic": "Regularization", "title": "Lasso Penalty", "difficulty": "Easy",
            "description": "Lasso (L1) regression penalizes the **absolute** weights (Equation 4-10):\n\n$$\\alpha \\sum_i |w_i|$$\n\nImplement `lasso_penalty(weights, alpha)`.",
            "examples": [{"input": "weights=[3,-4], alpha=0.5", "output": "3.5"}],
            "constraints": ["alpha >= 0."],
            "entry": "lasso_penalty",
            "starter": "def lasso_penalty(weights, alpha):\n    # your code here\n    pass\n",
            "tests": [
                {"call": "abs(lasso_penalty([3,-4],0.5) - 3.5) < 1e-9", "expected": "0.5*(3+4)"},
                {"call": "lasso_penalty([1,2],0) == 0", "expected": "alpha 0", "hidden": True},
            ],
        },
    ],
    "06": [
        {
            "topic": "AdaBoost", "title": "Weighted Error Rate", "difficulty": "Medium",
            "description": "AdaBoost weights training instances; a predictor's error is the total weight of the instances it misclassifies, over the total weight. Given `weights` and a parallel `correct` list (1 if predicted right, else 0), implement `weighted_error(weights, correct)`.",
            "examples": [{"input": "weights=[0.5,0.25,0.25], correct=[1,0,1]", "output": "0.25"}],
            "constraints": ["Weights sum > 0."],
            "entry": "weighted_error",
            "starter": "def weighted_error(weights, correct):\n    # your code here\n    pass\n",
            "tests": [
                {"call": "abs(weighted_error([0.5,0.25,0.25],[1,0,1]) - 0.25) < 1e-9", "expected": "weight of the one miss"},
                {"call": "weighted_error([0.5,0.5],[1,1]) == 0", "expected": "all correct -> 0", "hidden": True},
            ],
        },
        {
            "topic": "AdaBoost", "title": "Predictor Weight", "difficulty": "Medium",
            "description": "AdaBoost gives each predictor a weight (Equation 6-2):\n\n$$\\alpha = \\eta \\,\\log\\frac{1 - r}{r}$$\n\nwhere $r$ is its weighted error rate and $\\eta$ the learning rate. Implement `predictor_weight(error, lr=1.0)`.",
            "examples": [{"input": "error=0.25", "output": "1.0986...", "explanation": "log(3)"}],
            "constraints": ["0 < error < 1."],
            "hints": ["A perfect predictor (low error) gets a large positive weight."],
            "entry": "predictor_weight",
            "starter": "import math\n\ndef predictor_weight(error, lr=1.0):\n    # your code here\n    pass\n",
            "tests": [
                {"call": "abs(predictor_weight(0.5)) < 1e-9", "expected": "random guesser -> 0"},
                {"call": "abs(predictor_weight(0.25) - math.log(3)) < 1e-9", "expected": "log((1-.25)/.25)"},
                {"call": "predictor_weight(0.1) > predictor_weight(0.4)", "expected": "lower error -> higher weight", "hidden": True},
            ],
        },
    ],
    "07": [
        {
            "topic": "Projection", "title": "Project onto Components", "difficulty": "Medium",
            "description": "PCA projects a point onto the principal components (Equation 7-2): each coordinate is the dot product of the point with a component. Implement `project(point, components)` returning the list of projections.",
            "examples": [{"input": "point=[3,4], components=[[1,0],[0,1]]", "output": "[3, 4]"}],
            "constraints": ["Component length == point length."],
            "entry": "project",
            "starter": "def project(point, components):\n    # your code here\n    pass\n",
            "tests": [
                {"call": "project([3,4],[[1,0],[0,1]]) == [3,4]", "expected": "identity basis"},
                {"call": "project([3,4],[[1,0]]) == [3]", "expected": "reduce to 1D", "hidden": True},
            ],
        },
    ],
    "08": [
        {
            "topic": "K-Means", "title": "Inertia", "difficulty": "Medium",
            "description": "K-Means quality is measured by **inertia** (Equation 8-1): the sum of squared distances from each point to its nearest centroid. Implement `inertia(points, centroids)`.",
            "examples": [{"input": "points=[[1,0],[0,0]], centroids=[[0,0]]", "output": "1.0", "explanation": "1^2 + 0"}],
            "constraints": ["At least one centroid."],
            "hints": ["For each point add the squared distance to its closest centroid."],
            "entry": "inertia",
            "starter": "def inertia(points, centroids):\n    # your code here\n    pass\n",
            "tests": [
                {"call": "abs(inertia([[1,0],[0,0]],[[0,0]]) - 1.0) < 1e-9", "expected": "one point at distance 1"},
                {"call": "abs(inertia([[0,0],[10,0]],[[0,0],[10,0]])) < 1e-9", "expected": "centroids on points -> 0", "hidden": True},
            ],
        },
    ],
    "09": [
        {
            "topic": "Learning Rule", "title": "Perceptron Update", "difficulty": "Medium",
            "description": "The perceptron learning rule (Equation 9-3) nudges weights toward correct predictions:\n\n$$w_i \\leftarrow w_i + \\eta\\,(y - \\hat{y})\\,x_i$$\n\nImplement `perceptron_update(weights, x, y_true, y_pred, lr)` returning the new weights.",
            "examples": [{"input": "w=[0,0], x=[1,1], y_true=1, y_pred=0, lr=1", "output": "[1, 1]"}],
            "constraints": ["weights and x equal length."],
            "entry": "perceptron_update",
            "starter": "def perceptron_update(weights, x, y_true, y_pred, lr):\n    # your code here\n    pass\n",
            "tests": [
                {"call": "perceptron_update([0,0],[1,1],1,0,1) == [1,1]", "expected": "missed positive -> increase"},
                {"call": "perceptron_update([2,3],[1,1],1,1,1) == [2,3]", "expected": "correct -> unchanged", "hidden": True},
            ],
        },
    ],
    "11": [
        {
            "topic": "Initialization", "title": "Glorot Initialization Scale", "difficulty": "Easy",
            "description": "Glorot (Xavier) initialization uses standard deviation $\\sqrt{2 / (n_{\\text{in}} + n_{\\text{out}})}$. Implement `glorot_std(fan_in, fan_out)`.",
            "examples": [{"input": "fan_in=1, fan_out=1", "output": "1.0"}],
            "constraints": ["fan_in + fan_out > 0."],
            "entry": "glorot_std",
            "starter": "import math\n\ndef glorot_std(fan_in, fan_out):\n    # your code here\n    pass\n",
            "tests": [
                {"call": "abs(glorot_std(1,1) - 1.0) < 1e-9", "expected": "sqrt(2/2)"},
                {"call": "abs(glorot_std(3,1) - math.sqrt(0.5)) < 1e-9", "expected": "sqrt(2/4)", "hidden": True},
            ],
        },
        {
            "topic": "Optimizers", "title": "Momentum Update", "difficulty": "Medium",
            "description": "Momentum optimization accumulates a velocity (Equation 11-4):\n\n$$m \\leftarrow \\beta m + \\nabla$$\n\nImplement `momentum(velocity, grad, beta)` returning the new velocity.",
            "examples": [{"input": "velocity=10, grad=5, beta=0.9", "output": "14.0"}],
            "constraints": ["0 <= beta < 1."],
            "entry": "momentum",
            "starter": "def momentum(velocity, grad, beta):\n    # your code here\n    pass\n",
            "tests": [
                {"call": "abs(momentum(10,5,0.9) - 14.0) < 1e-9", "expected": "0.9*10 + 5"},
                {"call": "abs(momentum(0,5,0.9) - 5.0) < 1e-9", "expected": "first step", "hidden": True},
            ],
        },
    ],
    "12": [
        {
            "topic": "Pooling", "title": "1D Average Pooling", "difficulty": "Easy",
            "description": "Average pooling takes the mean of each non-overlapping window. Implement `avg_pool1d(xs, size)` (assume `len(xs)` divisible by `size`).",
            "examples": [{"input": "xs=[1,3,2,4], size=2", "output": "[2.0, 3.0]"}],
            "constraints": ["len(xs) % size == 0."],
            "entry": "avg_pool1d",
            "starter": "def avg_pool1d(xs, size):\n    # your code here\n    pass\n",
            "tests": [
                {"call": "avg_pool1d([1,3,2,4],2) == [2.0,3.0]", "expected": "mean per window"},
                {"call": "avg_pool1d([2,2,2],3) == [2.0]", "expected": "single window", "hidden": True},
            ],
        },
    ],
    "13": [
        {
            "topic": "Recurrent Cell", "title": "RNN Step", "difficulty": "Hard",
            "description": "A single recurrent neuron's output for one time step (Equation 13-1):\n\n$$h = \\tanh\\!\\left(W_x \\cdot x + w_h\\, h_{prev} + b\\right)$$\n\nImplement `rnn_step(wx, x, wh, h_prev, b)` where `wx`/`x` are vectors and `wh`, `h_prev`, `b` scalars.",
            "examples": [{"input": "wx=[1,1], x=[1,1], wh=0, h_prev=0, b=0", "output": "0.964...", "explanation": "tanh(2)"}],
            "constraints": ["wx and x equal length."],
            "hints": ["Dot wx·x, add wh*h_prev and b, then math.tanh."],
            "entry": "rnn_step",
            "starter": "import math\n\ndef rnn_step(wx, x, wh, h_prev, b):\n    # your code here\n    pass\n",
            "tests": [
                {"call": "abs(rnn_step([1,1],[1,1],0,0,0) - math.tanh(2)) < 1e-9", "expected": "tanh of the weighted input"},
                {"call": "abs(rnn_step([0,0],[1,1],0,0,0)) < 1e-9", "expected": "tanh(0) = 0", "hidden": True},
            ],
        },
    ],
    "18": [
        {
            "topic": "Sparsity", "title": "KL Divergence (Bernoulli)", "difficulty": "Hard",
            "description": "Sparse autoencoders penalize deviation from a target activation $p$ via the KL divergence between two Bernoulli distributions (Equation 18-2):\n\n$$D_{KL}(p \\,\\|\\, q) = p\\log\\frac{p}{q} + (1-p)\\log\\frac{1-p}{1-q}$$\n\nImplement `kl_divergence(p, q)`.",
            "examples": [{"input": "p=0.5, q=0.5", "output": "0.0"}],
            "constraints": ["0 < p, q < 1."],
            "entry": "kl_divergence",
            "starter": "import math\n\ndef kl_divergence(p, q):\n    # your code here\n    pass\n",
            "tests": [
                {"call": "abs(kl_divergence(0.5,0.5)) < 1e-9", "expected": "same distribution -> 0"},
                {"call": "kl_divergence(0.2,0.5) > 0", "expected": "divergence is non-negative", "hidden": True},
            ],
        },
    ],
}


# Reference solutions, keyed by entry function name. Used as the "Show solution"
# answer in the UI; verified by the test-suite in this repo. Covers ch1-3 (hand
# authored elsewhere) too, so it is the single source of truth for solutions.
SOLUTIONS = {
    # ch1-3
    "mae": "def mae(y_true, y_pred):\n    n = len(y_true)\n    return sum(abs(a - b) for a, b in zip(y_true, y_pred)) / n\n",
    "accuracy": "def accuracy(y_true, y_pred):\n    n = len(y_true)\n    return sum(1 for a, b in zip(y_true, y_pred) if a == b) / n\n",
    "split_sizes": "import math\n\ndef split_sizes(n, test_ratio):\n    test = math.floor(n * test_ratio)\n    return (n - test, test)\n",
    "rmse": "import math\n\ndef rmse(y_true, y_pred):\n    n = len(y_true)\n    return math.sqrt(sum((a - b) ** 2 for a, b in zip(y_true, y_pred)) / n)\n",
    "min_max_scale": "def min_max_scale(xs):\n    lo, hi = min(xs), max(xs)\n    if hi == lo:\n        return [0.0 for _ in xs]\n    return [(x - lo) / (hi - lo) for x in xs]\n",
    "stratified_test_counts": "import math\nfrom collections import Counter\n\ndef stratified_test_counts(labels, test_ratio):\n    return {k: math.floor(c * test_ratio) for k, c in Counter(labels).items()}\n",
    "confusion": "def confusion(y_true, y_pred):\n    tp = fp = tn = fn = 0\n    for t, p in zip(y_true, y_pred):\n        if t == 1 and p == 1: tp += 1\n        elif t == 0 and p == 1: fp += 1\n        elif t == 0 and p == 0: tn += 1\n        else: fn += 1\n    return {'tp': tp, 'fp': fp, 'tn': tn, 'fn': fn}\n",
    "precision": "def precision(tp, fp):\n    return tp / (tp + fp) if (tp + fp) else 0.0\n",
    "recall": "def recall(tp, fn):\n    return tp / (tp + fn) if (tp + fn) else 0.0\n",
    "f1": "def f1(precision, recall):\n    if precision + recall == 0:\n        return 0.0\n    return 2 * precision * recall / (precision + recall)\n",
    # ch4
    "mse": "def mse(y_true, y_pred):\n    n = len(y_true)\n    return sum((a - b) ** 2 for a, b in zip(y_true, y_pred)) / n\n",
    "sigmoid": "import math\n\ndef sigmoid(z):\n    return 1 / (1 + math.exp(-z))\n",
    "gd_step": "def gd_step(theta, grad, lr):\n    return [t - lr * g for t, g in zip(theta, grad)]\n",
    "r2_score": "def r2_score(y_true, y_pred):\n    m = sum(y_true) / len(y_true)\n    ss_res = sum((a - b) ** 2 for a, b in zip(y_true, y_pred))\n    ss_tot = sum((a - m) ** 2 for a in y_true)\n    return 1 - ss_res / ss_tot\n",
    "ridge_penalty": "def ridge_penalty(weights, alpha):\n    return alpha * sum(w * w for w in weights)\n",
    "predict": "def predict(theta, x):\n    return theta[0] + sum(t * xi for t, xi in zip(theta[1:], x))\n",
    "lasso_penalty": "def lasso_penalty(weights, alpha):\n    return alpha * sum(abs(w) for w in weights)\n",
    # ch5
    "gini": "def gini(counts):\n    total = sum(counts)\n    return 1 - sum((c / total) ** 2 for c in counts)\n",
    "entropy": "import math\n\ndef entropy(counts):\n    total = sum(counts)\n    return -sum((c / total) * math.log2(c / total) for c in counts if c > 0)\n",
    "weighted_gini": "def weighted_gini(left, right):\n    def g(c):\n        t = sum(c)\n        return 1 - sum((x / t) ** 2 for x in c)\n    nl, nr = sum(left), sum(right)\n    n = nl + nr\n    return nl / n * g(left) + nr / n * g(right)\n",
    "information_gain": "import math\n\ndef information_gain(parent, children):\n    def h(c):\n        t = sum(c)\n        return -sum((x / t) * math.log2(x / t) for x in c if x > 0)\n    n = sum(parent)\n    return h(parent) - sum(sum(c) / n * h(c) for c in children)\n",
    # ch6
    "majority_vote": "from collections import Counter\n\ndef majority_vote(votes):\n    cnt = Counter(votes)\n    top = max(cnt.values())\n    return min(k for k, v in cnt.items() if v == top)\n",
    "soft_vote": "def soft_vote(probas):\n    n = len(probas[0])\n    avg = [sum(row[i] for row in probas) / len(probas) for i in range(n)]\n    return avg.index(max(avg))\n",
    "weighted_vote": "def weighted_vote(votes, weights):\n    totals = {}\n    for v, w in zip(votes, weights):\n        totals[v] = totals.get(v, 0) + w\n    top = max(totals.values())\n    return min(k for k, t in totals.items() if abs(t - top) < 1e-12)\n",
    "weighted_error": "def weighted_error(weights, correct):\n    return sum(w for w, c in zip(weights, correct) if not c) / sum(weights)\n",
    "predictor_weight": "import math\n\ndef predictor_weight(error, lr=1.0):\n    return lr * math.log((1 - error) / error)\n",
    # ch7
    "mean_center": "def mean_center(xs):\n    m = sum(xs) / len(xs)\n    return [x - m for x in xs]\n",
    "explained_variance_ratio": "def explained_variance_ratio(variances):\n    total = sum(variances)\n    return [v / total for v in variances]\n",
    "variance": "def variance(xs):\n    m = sum(xs) / len(xs)\n    return sum((x - m) ** 2 for x in xs) / len(xs)\n",
    "n_components": "def n_components(ratios, threshold):\n    cum = 0\n    for i, r in enumerate(ratios, 1):\n        cum += r\n        if cum >= threshold - 1e-12:\n            return i\n    return len(ratios)\n",
    "project": "def project(point, components):\n    return [sum(p * c for p, c in zip(point, comp)) for comp in components]\n",
    # ch8
    "euclidean": "import math\n\ndef euclidean(a, b):\n    return math.sqrt(sum((x - y) ** 2 for x, y in zip(a, b)))\n",
    "nearest_centroid": "import math\n\ndef nearest_centroid(point, centroids):\n    def d(c):\n        return math.sqrt(sum((x - y) ** 2 for x, y in zip(point, c)))\n    dists = [d(c) for c in centroids]\n    return dists.index(min(dists))\n",
    "assign_clusters": "import math\n\ndef assign_clusters(points, centroids):\n    def nearest(p):\n        ds = [math.sqrt(sum((x - y) ** 2 for x, y in zip(p, c))) for c in centroids]\n        return ds.index(min(ds))\n    return [nearest(p) for p in points]\n",
    "centroid": "def centroid(points):\n    n = len(points[0])\n    return [sum(p[i] for p in points) / len(points) for i in range(n)]\n",
    "inertia": "def inertia(points, centroids):\n    total = 0\n    for p in points:\n        total += min(sum((a - b) ** 2 for a, b in zip(p, c)) for c in centroids)\n    return total\n",
    # ch9
    "step": "def step(z):\n    return 1 if z >= 0 else 0\n",
    "perceptron": "def perceptron(weights, bias, x):\n    z = sum(w * xi for w, xi in zip(weights, x)) + bias\n    return 1 if z >= 0 else 0\n",
    "dense": "def dense(W, b, x):\n    return [sum(w * xi for w, xi in zip(row, x)) + bias for row, bias in zip(W, b)]\n",
    "perceptron_update": "def perceptron_update(weights, x, y_true, y_pred, lr):\n    return [w + lr * (y_true - y_pred) * xi for w, xi in zip(weights, x)]\n",
    # ch10
    "relu": "def relu(xs):\n    return [x if x > 0 else 0 for x in xs]\n",
    "softmax": "import math\n\ndef softmax(xs):\n    m = max(xs)\n    exps = [math.exp(x - m) for x in xs]\n    s = sum(exps)\n    return [e / s for e in exps]\n",
    "leaky_relu": "def leaky_relu(xs, alpha=0.01):\n    return [x if x > 0 else alpha * x for x in xs]\n",
    "bce": "import math\n\ndef bce(y, p):\n    return -(y * math.log(p) + (1 - y) * math.log(1 - p))\n",
    # ch11
    "standardize": "import math\n\ndef standardize(xs, eps=1e-5):\n    m = sum(xs) / len(xs)\n    var = sum((x - m) ** 2 for x in xs) / len(xs)\n    return [(x - m) / math.sqrt(var + eps) for x in xs]\n",
    "decay_lr": "import math\n\ndef decay_lr(lr0, k, t):\n    return lr0 * math.exp(-k * t)\n",
    "clip_by_norm": "import math\n\ndef clip_by_norm(vec, max_norm):\n    norm = math.sqrt(sum(v * v for v in vec))\n    if norm <= max_norm:\n        return vec\n    return [v * max_norm / norm for v in vec]\n",
    "he_std": "import math\n\ndef he_std(fan_in):\n    return math.sqrt(2 / fan_in)\n",
    "glorot_std": "import math\n\ndef glorot_std(fan_in, fan_out):\n    return math.sqrt(2 / (fan_in + fan_out))\n",
    "momentum": "def momentum(velocity, grad, beta):\n    return beta * velocity + grad\n",
    # ch12
    "conv1d": "def conv1d(signal, kernel):\n    k = len(kernel)\n    return [sum(signal[i + j] * kernel[j] for j in range(k))\n            for i in range(len(signal) - k + 1)]\n",
    "out_size": "def out_size(n, k, s, p):\n    return (n - k + 2 * p) // s + 1\n",
    "max_pool1d": "def max_pool1d(xs, size):\n    return [max(xs[i:i + size]) for i in range(0, len(xs), size)]\n",
    "avg_pool1d": "def avg_pool1d(xs, size):\n    return [sum(xs[i:i + size]) / size for i in range(0, len(xs), size)]\n",
    "conv_params": "def conv_params(filters, k, channels):\n    return filters * (k * channels + 1)\n",
    # ch13
    "naive_forecast": "def naive_forecast(series):\n    return series[-1]\n",
    "windows": "def windows(series, size):\n    return [series[i:i + size] for i in range(len(series) - size + 1)]\n",
    "moving_average": "def moving_average(xs, w):\n    return [sum(xs[i:i + w]) / w for i in range(len(xs) - w + 1)]\n",
    "seasonal_naive": "def seasonal_naive(series, period):\n    return series[-period]\n",
    "rnn_step": "import math\n\ndef rnn_step(wx, x, wh, h_prev, b):\n    z = sum(a * c for a, c in zip(wx, x)) + wh * h_prev + b\n    return math.tanh(z)\n",
    # ch14
    "char_vocab": "def char_vocab(text):\n    return {c: i for i, c in enumerate(sorted(set(text)))}\n",
    "bag_of_words": "def bag_of_words(tokens, vocab):\n    return [tokens.count(w) for w in vocab]\n",
    "encode": "def encode(tokens, vocab):\n    return [vocab.get(t, -1) for t in tokens]\n",
    "pad_sequence": "def pad_sequence(seq, length, pad=0):\n    if len(seq) >= length:\n        return seq[:length]\n    return seq + [pad] * (length - len(seq))\n",
    # ch15
    "attention_scores": "import math\n\ndef attention_scores(q, keys):\n    d = len(q)\n    return [sum(qi * ki for qi, ki in zip(q, k)) / math.sqrt(d) for k in keys]\n",
    "attention_output": "def attention_output(weights, values):\n    n = len(values[0])\n    return [sum(w * v[i] for w, v in zip(weights, values)) for i in range(n)]\n",
    # ch16
    "num_patches": "def num_patches(img, patch):\n    return (img // patch) ** 2\n",
    "patchify": "def patchify(seq, patch):\n    return [seq[i:i + patch] for i in range(0, len(seq), patch)]\n",
    "seq_len": "def seq_len(img, patch):\n    return (img // patch) ** 2 + 1\n",
    "flatten_patches": "def flatten_patches(patches):\n    return [v for patch in patches for v in patch]\n",
    # ch17
    "quantize": "def quantize(x, scale, zero_point):\n    return max(-128, min(127, round(x / scale) + zero_point))\n",
    "dequantize": "def dequantize(q, scale, zero_point):\n    return (q - zero_point) * scale\n",
    "compression_ratio": "def compression_ratio(orig_bits, quant_bits):\n    return orig_bits / quant_bits\n",
    "memory_saving": "def memory_saving(orig_bits, quant_bits):\n    return 100 * (1 - quant_bits / orig_bits)\n",
    # ch18
    "recon_error": "def recon_error(x, x_hat):\n    n = len(x)\n    return sum((a - b) ** 2 for a, b in zip(x, x_hat)) / n\n",
    "interpolate": "def interpolate(a, b, t):\n    return [(1 - t) * ai + t * bi for ai, bi in zip(a, b)]\n",
    "l1_recon": "def l1_recon(x, x_hat):\n    n = len(x)\n    return sum(abs(a - b) for a, b in zip(x, x_hat)) / n\n",
    "kl_divergence": "import math\n\ndef kl_divergence(p, q):\n    return p * math.log(p / q) + (1 - p) * math.log((1 - p) / (1 - q))\n",
    # ch19
    "discounted_return": "def discounted_return(rewards, gamma):\n    return sum((gamma ** t) * r for t, r in enumerate(rewards))\n",
    "q_update": "def q_update(q, reward, gamma, max_next, alpha):\n    return q + alpha * (reward + gamma * max_next - q)\n",
    "greedy_action": "def greedy_action(values):\n    return values.index(max(values))\n",
    "td_error": "def td_error(reward, gamma, max_next, q):\n    return reward + gamma * max_next - q\n",
}


def main():
    for cid, extra in EXTRA.items():
        CH.setdefault(cid, [])
        CH[cid] = CH[cid] + extra
    for cid, extra in EXTRA2.items():
        CH.setdefault(cid, [])
        CH[cid] = CH[cid] + extra
    # Patch hand-authored ch1-3 files with their reference solutions too.
    for cid in ("01", "02", "03"):
        path = os.path.join(OUT, cid, "challenges.json")
        if not os.path.exists(path):
            continue
        problems = json.load(open(path))
        for prob in problems:
            sol = SOLUTIONS.get(prob["entry"])
            if sol:
                prob["solution"] = sol
        json.dump(problems, open(path, "w"), indent=2, ensure_ascii=False)
        print(f"{cid}: solutions added to {len(problems)} hand-authored problems")
    manifest_path = os.path.join(OUT, "manifest.json")
    manifest = json.load(open(manifest_path))
    by_id = {c["id"]: c for c in manifest}
    for cid, problems in CH.items():
        folder = os.path.join(OUT, cid)
        os.makedirs(folder, exist_ok=True)
        # assign a stable unique id + attach the reference solution
        for idx, prob in enumerate(problems, 1):
            prob.setdefault("id", f"ch{int(cid)}-c{idx}")
            sol = SOLUTIONS.get(prob["entry"])
            if sol:
                prob["solution"] = sol
        with open(os.path.join(folder, "challenges.json"), "w") as f:
            json.dump(problems, f, indent=2, ensure_ascii=False)
        if cid in by_id:
            by_id[cid]["challenges"] = "challenges.json"
        print(f"{cid}: {len(problems)} challenges")
    json.dump(manifest, open(manifest_path, "w"), indent=2, ensure_ascii=False)
    print("manifest updated")


if __name__ == "__main__":
    main()
