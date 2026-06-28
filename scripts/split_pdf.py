import fitz, os, os, shutil, json

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "Hands-On Machine Learning with Scikit-Learn and PyTorch - Aurélien Geron.pdf")
NB = os.path.join(ROOT, "handson-ml3")
OUT = os.path.join(ROOT, "public", "chapters")

# (book chapter number, title, 1-based start page in PDF)
chapters = [
    (1,  "The Machine Learning Landscape", 33),
    (2,  "End-to-End Machine Learning Project", 71),
    (3,  "Classification", 137),
    (4,  "Training Models", 165),
    (5,  "Decision Trees", 209),
    (6,  "Ensemble Learning and Random Forests", 225),
    (7,  "Dimensionality Reduction", 251),
    (8,  "Unsupervised Learning Techniques", 275),
    (9,  "Introduction to Artificial Neural Networks", 315),
    (10, "Building Neural Networks with PyTorch", 347),
    (11, "Training Deep Neural Networks", 393),
    (12, "Deep Computer Vision Using CNNs", 447),
    (13, "Processing Sequences Using RNNs and CNNs", 513),
    (14, "NLP with RNNs and Attention", 555),
    (15, "Transformers for NLP and Chatbots", 607),
    (16, "Vision and Multimodal Transformers", 673),
    (17, "Speeding Up Transformers", 723),
    (18, "Autoencoders, GANs, and Diffusion Models", 725),
    (19, "Reinforcement Learning", 771),
]
APPENDIX_START = 817  # end boundary for chapter 19

# book chapter -> notebook filename (topic match; None where no good match)
nb_map = {
    1: "01_the_machine_learning_landscape.ipynb",
    2: "02_end_to_end_machine_learning_project.ipynb",
    3: "03_classification.ipynb",
    4: "04_training_linear_models.ipynb",
    5: "06_decision_trees.ipynb",
    6: "07_ensemble_learning_and_random_forests.ipynb",
    7: "08_dimensionality_reduction.ipynb",
    8: "09_unsupervised_learning.ipynb",
    9: "10_neural_nets_with_keras.ipynb",
    # The book is the PyTorch edition; the handson-ml3 notebooks are the
    # Scikit/Keras edition, so chapters 10/15/16/17 have no 1:1 notebook —
    # map them to the closest available one.
    10: "12_custom_models_and_training_with_tensorflow.ipynb",
    11: "11_training_deep_neural_networks.ipynb",
    12: "14_deep_computer_vision_with_cnns.ipynb",
    13: "15_processing_sequences_using_rnns_and_cnns.ipynb",
    14: "16_nlp_with_rnns_and_attention.ipynb",
    15: "16_nlp_with_rnns_and_attention.ipynb",
    16: "14_deep_computer_vision_with_cnns.ipynb",
    17: "19_training_and_deploying_at_scale.ipynb",
    18: "17_autoencoders_gans_and_diffusion_models.ipynb",
    19: "18_reinforcement_learning.ipynb",
}

doc = fitz.open(SRC)
starts = [c[2] for c in chapters] + [APPENDIX_START]

manifest = []
for i, (num, title, start) in enumerate(chapters):
    cid = f"{num:02d}"
    folder = os.path.join(OUT, cid)
    os.makedirs(folder, exist_ok=True)
    end = starts[i + 1] - 1  # 1-based inclusive
    # extract pages [start-1, end-1] (0-based inclusive)
    sub = fitz.open()
    sub.insert_pdf(doc, from_page=start - 1, to_page=end - 1)
    pdf_path = os.path.join(folder, "chapter.pdf")
    sub.save(pdf_path, deflate=True, garbage=4)
    sub.close()

    entry = {"id": cid, "title": title, "pdf": "chapter.pdf"}

    nbf = nb_map.get(num)
    if nbf and os.path.exists(os.path.join(NB, nbf)):
        shutil.copy(os.path.join(NB, nbf), os.path.join(folder, "notebook.ipynb"))
        entry["notebook"] = "notebook.ipynb"
    # keep existing exercises/challenges if present
    if os.path.exists(os.path.join(folder, "exercises.json")):
        entry["exercises"] = "exercises.json"
    if os.path.exists(os.path.join(folder, "challenges.json")):
        entry["challenges"] = "challenges.json"

    size = os.path.getsize(pdf_path) / 1e6
    print(f"{cid} {title[:40]:40s} pages {start}-{end} ({end-start+1})  {size:.1f}MB  nb={'y' if 'notebook' in entry else '-'}")
    manifest.append(entry)

with open(os.path.join(OUT, "manifest.json"), "w") as f:
    json.dump(manifest, f, indent=2)
print("manifest written:", len(manifest), "chapters")
