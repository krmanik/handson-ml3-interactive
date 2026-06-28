# HOML Anki — chapter / section / subsection outline


## Chapter 1. The Machine Learning Landscape  (p.33)

- [ ] **What Is Machine Learning?**  _(p.34)_
- [ ] **Why Use Machine Learning?**  _(p.35)_
- [ ] **Examples of Applications**  _(p.38)_
- [ ] **Types of Machine Learning Systems**  _(p.39)_
  - [ ] Training Supervision  _(p.40)_
  - [ ] Batch Versus Online Learning  _(p.47)_
  - [ ] Instance-Based Versus Model-Based Learning  _(p.51)_
- [ ] **Main Challenges of Machine Learning**  _(p.57)_
  - [ ] Insufficient Quantity of Training Data  _(p.57)_
  - [ ] Nonrepresentative Training Data  _(p.59)_
  - [ ] Poor-Quality Data  _(p.61)_
  - [ ] Irrelevant Features  _(p.61)_
  - [ ] Overfitting the Training Data  _(p.61)_
  - [ ] Underfitting the Training Data  _(p.64)_
  - [ ] Deployment Issues  _(p.64)_
  - [ ] Stepping Back  _(p.64)_
- [ ] **Testing and Validating**  _(p.65)_
  - [ ] Hyperparameter Tuning and Model Selection  _(p.65)_
  - [ ] Data Mismatch  _(p.67)_
- [ ] **Exercises**  _(p.69)_

## Chapter 2. End-to-End Machine Learning Project  (p.71)

- [ ] **Working with Real Data**  _(p.71)_
- [ ] **Look at the Big Picture**  _(p.73)_
  - [ ] Frame the Problem  _(p.73)_
  - [ ] Select a Performance Measure  _(p.75)_
  - [ ] Check the Assumptions  _(p.77)_
- [ ] **Get the Data**  _(p.78)_
  - [ ] Running the Code Examples Using Google Colab  _(p.78)_
  - [ ] Saving Your Code Changes and Your Data  _(p.80)_
  - [ ] The Power and Danger of Interactivity  _(p.81)_
  - [ ] Book Code Versus Notebook Code  _(p.82)_
  - [ ] Download the Data  _(p.82)_
  - [ ] Take a Quick Look at the Data Structure  _(p.84)_
  - [ ] Create a Test Set  _(p.87)_
- [ ] **Explore and Visualize the Data to Gain Insights**  _(p.92)_
  - [ ] Visualizing Geographical Data  _(p.93)_
  - [ ] Look for Correlations  _(p.95)_
  - [ ] Experiment with Attribute Combinations  _(p.98)_
- [ ] **Prepare the Data for Machine Learning Algorithms**  _(p.99)_
  - [ ] Clean the Data  _(p.100)_
  - [ ] Handling Text and Categorical Attributes  _(p.103)_
  - [ ] Feature Scaling and Transformation  _(p.107)_
  - [ ] Custom Transformers  _(p.111)_
  - [ ] Transformation Pipelines  _(p.116)_
- [ ] **Select and Train a Model**  _(p.120)_
  - [ ] Train and Evaluate on the Training Set  _(p.120)_
  - [ ] Better Evaluation Using Cross-Validation  _(p.122)_
- [ ] **Fine-Tune Your Model**  _(p.124)_
  - [ ] Grid Search  _(p.124)_
  - [ ] Randomized Search  _(p.126)_
  - [ ] Ensemble Methods  _(p.127)_
  - [ ] Analyzing the Best Models and Their Errors  _(p.128)_
  - [ ] Evaluate Your System on the Test Set  _(p.129)_
- [ ] **Launch, Monitor, and Maintain Your System**  _(p.130)_
- [ ] **Try It Out!**  _(p.133)_
- [ ] **Exercises**  _(p.134)_

## Chapter 3. Classification  (p.137)

- [ ] **MNIST**  _(p.137)_
- [ ] **Training a Binary Classifier**  _(p.140)_
- [ ] **Performance Measures**  _(p.141)_
  - [ ] Measuring Accuracy Using Cross-Validation  _(p.141)_
  - [ ] Confusion Matrices  _(p.142)_
  - [ ] Precision and Recall  _(p.144)_
  - [ ] The Precision/Recall Trade-Off  _(p.145)_
  - [ ] The ROC Curve  _(p.150)_
- [ ] **Multiclass Classification**  _(p.154)_
- [ ] **Error Analysis**  _(p.156)_
- [ ] **Multilabel Classification**  _(p.160)_
- [ ] **Multioutput Classification**  _(p.162)_
- [ ] **Exercises**  _(p.163)_

## Chapter 4. Training Models  (p.165)

- [ ] **Linear Regression**  _(p.166)_
  - [ ] The Normal Equation  _(p.168)_
  - [ ] Computational Complexity  _(p.171)_
- [ ] **Gradient Descent**  _(p.172)_
  - [ ] Batch Gradient Descent  _(p.175)_
  - [ ] Stochastic Gradient Descent  _(p.178)_
  - [ ] Mini-Batch Gradient Descent  _(p.181)_
- [ ] **Polynomial Regression**  _(p.183)_
- [ ] **Learning Curves**  _(p.184)_
- [ ] **Regularized Linear Models**  _(p.189)_
  - [ ] Ridge Regression  _(p.189)_
  - [ ] Lasso Regression  _(p.192)_
  - [ ] Elastic Net Regression  _(p.195)_
  - [ ] Early Stopping  _(p.196)_
- [ ] **Logistic Regression**  _(p.197)_
  - [ ] Estimating Probabilities  _(p.198)_
  - [ ] Training and Cost Function  _(p.199)_
  - [ ] Decision Boundaries  _(p.200)_
  - [ ] Softmax Regression  _(p.204)_
- [ ] **Exercises**  _(p.207)_

## Chapter 5. Decision Trees  (p.209)

- [ ] **Training and Visualizing a Decision Tree**  _(p.209)_
- [ ] **Making Predictions**  _(p.211)_
- [ ] **Estimating Class Probabilities**  _(p.213)_
- [ ] **The CART Training Algorithm**  _(p.213)_
- [ ] **Computational Complexity**  _(p.215)_
- [ ] **Gini Impurity or Entropy?**  _(p.215)_
- [ ] **Regularization Hyperparameters**  _(p.216)_
- [ ] **Regression**  _(p.218)_
- [ ] **Sensitivity to Axis Orientation**  _(p.220)_
- [ ] **Decision Trees Have a High Variance**  _(p.222)_
- [ ] **Exercises**  _(p.223)_

## Chapter 6. Ensemble Learning and Random Forests  (p.225)

- [ ] **Voting Classifiers**  _(p.226)_
- [ ] **Bagging and Pasting**  _(p.229)_
  - [ ] Bagging and Pasting in Scikit-Learn  _(p.231)_
  - [ ] Out-of-Bag Evaluation  _(p.232)_
  - [ ] Random Patches and Random Subspaces  _(p.233)_
- [ ] **Random Forests**  _(p.234)_
  - [ ] Extra-Trees  _(p.235)_
  - [ ] Feature Importance  _(p.236)_
- [ ] **Boosting**  _(p.237)_
  - [ ] AdaBoost  _(p.237)_
  - [ ] Gradient Boosting  _(p.240)_
  - [ ] Histogram-Based Gradient Boosting  _(p.244)_
- [ ] **Stacking**  _(p.245)_
- [ ] **Exercises**  _(p.249)_

## Chapter 7. Dimensionality Reduction  (p.251)

- [ ] **The Curse of Dimensionality**  _(p.252)_
- [ ] **Main Approaches for Dimensionality Reduction**  _(p.253)_
  - [ ] Projection  _(p.253)_
  - [ ] Manifold Learning  _(p.255)_
- [ ] **PCA**  _(p.257)_
  - [ ] Preserving the Variance  _(p.257)_
  - [ ] Principal Components  _(p.258)_
  - [ ] Projecting Down to d Dimensions  _(p.260)_
  - [ ] Using Scikit-Learn  _(p.260)_
  - [ ] Explained Variance Ratio  _(p.261)_
  - [ ] Choosing the Right Number of Dimensions  _(p.261)_
  - [ ] PCA for Compression  _(p.263)_
  - [ ] Randomized PCA  _(p.264)_
  - [ ] Incremental PCA  _(p.264)_
- [ ] **Random Projection**  _(p.266)_
- [ ] **LLE**  _(p.269)_
- [ ] **Other Dimensionality Reduction Techniques**  _(p.271)_
- [ ] **Exercises**  _(p.272)_

## Chapter 8. Unsupervised Learning Techniques  (p.275)

- [ ] **Clustering Algorithms: k-means and DBSCAN**  _(p.276)_
  - [ ] k-Means Clustering  _(p.279)_
  - [ ] Limits of k-Means  _(p.288)_
  - [ ] Using Clustering for Image Segmentation  _(p.289)_
  - [ ] Using Clustering for Semi-Supervised Learning  _(p.291)_
  - [ ] DBSCAN  _(p.295)_
  - [ ] Other Clustering Algorithms  _(p.297)_
- [ ] **Gaussian Mixtures**  _(p.299)_
  - [ ] Using Gaussian Mixtures for Anomaly Detection  _(p.304)_
  - [ ] Selecting the Number of Clusters  _(p.305)_
  - [ ] Bayesian Gaussian Mixture Models  _(p.308)_
  - [ ] Other Algorithms for Anomaly and Novelty Detection  _(p.309)_
- [ ] **Exercises**  _(p.310)_

## Chapter 9. Introduction to Artificial Neural Networks  (p.315)

- [ ] **From Biological to Artificial Neurons**  _(p.316)_
  - [ ] Biological Neurons  _(p.317)_
  - [ ] Logical Computations with Neurons  _(p.319)_
  - [ ] The Perceptron  _(p.320)_
  - [ ] The Multilayer Perceptron and Backpropagation  _(p.324)_
- [ ] **Building and Training MLPs with Scikit-Learn**  _(p.330)_
  - [ ] Regression MLPs  _(p.330)_
  - [ ] Classification MLPs  _(p.333)_
- [ ] **Hyperparameter Tuning Guidelines**  _(p.338)_
  - [ ] Number of Hidden Layers  _(p.338)_
  - [ ] Number of Neurons per Hidden Layer  _(p.339)_
  - [ ] Learning Rate  _(p.340)_
  - [ ] Batch Size  _(p.341)_
  - [ ] Other Hyperparameters  _(p.342)_
- [ ] **Exercises**  _(p.343)_

## Chapter 10. Building Neural Networks with PyTorch  (p.347)

- [ ] **PyTorch Fundamentals**  _(p.348)_
  - [ ] PyTorch Tensors  _(p.348)_
  - [ ] Hardware Acceleration  _(p.351)_
  - [ ] Autograd  _(p.353)_
- [ ] **Implementing Linear Regression**  _(p.357)_
  - [ ] Linear Regression Using Tensors and Autograd  _(p.358)_
  - [ ] Linear Regression Using PyTorch’s High-Level API  _(p.360)_
- [ ] **Implementing a Regression MLP**  _(p.364)_
- [ ] **Implementing Mini-Batch Gradient 
Descent Using DataLoaders**  _(p.365)_
- [ ] **Model Evaluation**  _(p.367)_
- [ ] **Building Nonsequential Models Using Custom Modules**  _(p.370)_
  - [ ] Building Models with Multiple Inputs  _(p.372)_
  - [ ] Building Models with Multiple Outputs  _(p.374)_
- [ ] **Building an Image Classifier with PyTorch**  _(p.376)_
  - [ ] Using TorchVision to Load the Dataset  _(p.376)_
  - [ ] Building the Classifier  _(p.378)_
- [ ] **Fine-Tuning Neural Network 
Hyperparameters with Optuna**  _(p.382)_
- [ ] **Saving and Loading PyTorch Models**  _(p.386)_
- [ ] **Compiling and Optimizing a PyTorch Model**  _(p.388)_
- [ ] **Exercises**  _(p.390)_

## Chapter 11. Training Deep Neural Networks  (p.393)

- [ ] **The Vanishing/Exploding Gradients Problems**  _(p.394)_
  - [ ] Glorot Initialization and He Initialization  _(p.395)_
  - [ ] Better Activation Functions  _(p.398)_
  - [ ] Batch Normalization  _(p.405)_
  - [ ] Layer Normalization  _(p.411)_
  - [ ] Gradient Clipping  _(p.412)_
- [ ] **Reusing Pretrained Layers**  _(p.413)_
  - [ ] Transfer Learning with PyTorch  _(p.414)_
  - [ ] Unsupervised Pretraining  _(p.416)_
  - [ ] Pretraining on an Auxiliary Task  _(p.418)_
- [ ] **Faster Optimizers**  _(p.419)_
  - [ ] Momentum  _(p.419)_
  - [ ] Nesterov Accelerated Gradient  _(p.420)_
  - [ ] AdaGrad  _(p.422)_
  - [ ] RMSProp  _(p.423)_
  - [ ] Adam  _(p.424)_
  - [ ] AdaMax  _(p.425)_
  - [ ] NAdam  _(p.425)_
  - [ ] AdamW  _(p.426)_
- [ ] **Learning Rate Scheduling**  _(p.428)_
  - [ ] Exponential Scheduling  _(p.429)_
  - [ ] Cosine Annealing  _(p.430)_
  - [ ] Performance Scheduling  _(p.431)_
  - [ ] Warming Up the Learning Rate  _(p.431)_
  - [ ] Cosine Annealing with Warm Restarts  _(p.433)_
  - [ ] 1cycle Scheduling  _(p.434)_
- [ ] **Avoiding Overfitting Through Regularization**  _(p.435)_
  - [ ] ℓ1 and ℓ2 Regularization  _(p.435)_
  - [ ] Dropout  _(p.437)_
  - [ ] Monte Carlo Dropout  _(p.440)_
  - [ ] Max-Norm Regularization  _(p.442)_
- [ ] **Practical Guidelines**  _(p.443)_
- [ ] **Exercises**  _(p.444)_

## Chapter 12. Deep Computer Vision Using Convolutional Neural Networks  (p.447)

- [ ] **The Architecture of the Visual Cortex**  _(p.448)_
- [ ] **Convolutional Layers**  _(p.449)_
  - [ ] Filters  _(p.452)_
  - [ ] Stacking Multiple Feature Maps  _(p.453)_
  - [ ] Implementing Convolutional Layers with PyTorch  _(p.455)_
- [ ] **Pooling Layers**  _(p.459)_
- [ ] **Implementing Pooling Layers with PyTorch**  _(p.461)_
- [ ] **CNN Architectures**  _(p.463)_
  - [ ] LeNet-5  _(p.467)_
  - [ ] AlexNet  _(p.467)_
  - [ ] GoogLeNet  _(p.470)_
  - [ ] ResNet  _(p.473)_
  - [ ] Xception  _(p.477)_
  - [ ] SENet  _(p.479)_
  - [ ] Other Noteworthy Architectures  _(p.481)_
  - [ ] Choosing the Right CNN Architecture  _(p.483)_
  - [ ] GPU RAM Requirements: Inference Versus Training  _(p.484)_
  - [ ] Reversible Residual Networks (RevNets)  _(p.486)_
- [ ] **Implementing a ResNet-34 CNN Using PyTorch**  _(p.487)_
- [ ] **Using TorchVision’s Pretrained Models**  _(p.488)_
- [ ] **Pretrained Models for Transfer Learning**  _(p.490)_
- [ ] **Classification and Localization**  _(p.494)_
- [ ] **Object Detection**  _(p.498)_
  - [ ] Fully Convolutional Networks  _(p.500)_
  - [ ] You Only Look Once  _(p.502)_
- [ ] **Object Tracking**  _(p.506)_
- [ ] **Semantic Segmentation**  _(p.507)_
- [ ] **Exercises**  _(p.511)_

## Chapter 13. Processing Sequences Using RNNs and CNNs  (p.513)

- [ ] **Recurrent Neurons and Layers**  _(p.514)_
  - [ ] Memory Cells  _(p.516)_
  - [ ] Input and Output Sequences  _(p.517)_
- [ ] **Training RNNs**  _(p.519)_
- [ ] **Forecasting a Time Series**  _(p.520)_
  - [ ] The ARMA Model Family  _(p.525)_
  - [ ] Preparing the Data for Machine Learning Models  _(p.528)_
  - [ ] Forecasting Using a Linear Model  _(p.530)_
  - [ ] Forecasting Using a Simple RNN  _(p.531)_
  - [ ] Forecasting Using a Deep RNN  _(p.534)_
  - [ ] Forecasting Multivariate Time Series  _(p.535)_
  - [ ] Forecasting Several Time Steps Ahead  _(p.536)_
  - [ ] Forecasting Using a Sequence-to-Sequence Model  _(p.539)_
- [ ] **Handling Long Sequences**  _(p.541)_
  - [ ] Fighting the Unstable Gradients Problem  _(p.542)_
  - [ ] Tackling the Short-Term Memory Problem  _(p.543)_
- [ ] **Exercises**  _(p.553)_

## Chapter 14. Natural Language Processing with RNNs and Attention  (p.555)

- [ ] **Generating Shakespearean Text Using a Character RNN**  _(p.556)_
  - [ ] Creating the Training Dataset  _(p.557)_
  - [ ] Embeddings  _(p.560)_
  - [ ] Building and Training the Char-RNN Model  _(p.563)_
  - [ ] Generating Fake Shakespearean Text  _(p.565)_
- [ ] **Sentiment Analysis Using Hugging Face Libraries**  _(p.567)_
  - [ ] Tokenization Using the Hugging Face Tokenizers Library  _(p.568)_
  - [ ] Reusing Pretrained Tokenizers  _(p.574)_
  - [ ] Building and Training a Sentiment Analysis Model  _(p.576)_
  - [ ] Bidirectional RNNs  _(p.579)_
  - [ ] Reusing Pretrained Embeddings and Language Models  _(p.581)_
  - [ ] Task-Specific Classes  _(p.583)_
  - [ ] The Trainer API  _(p.585)_
  - [ ] Hugging Face Pipelines  _(p.587)_
- [ ] **An Encoder-Decoder Network for 
Neural Machine Translation**  _(p.590)_
- [ ] **Beam Search**  _(p.597)_
- [ ] **Attention Mechanisms**  _(p.599)_
- [ ] **Exercises**  _(p.605)_

## Chapter 15. Transformers for Natural Language Processing and Chatbots  (p.607)

- [ ] **Attention Is All You Need: The Original 
Transformer Architecture**  _(p.611)_
  - [ ] Positional Encodings  _(p.614)_
  - [ ] Multi-Head Attention  _(p.615)_
  - [ ] Building the Rest of the Transformer  _(p.620)_
- [ ] **Building an English-to-Spanish Transformer**  _(p.622)_
- [ ] **Encoder-Only Transformers for Natural 
Language Understanding**  _(p.624)_
  - [ ] BERT’s Architecture  _(p.625)_
  - [ ] BERT Pretraining  _(p.625)_
  - [ ] BERT Fine-Tuning  _(p.628)_
  - [ ] Other Encoder-Only Models  _(p.633)_
- [ ] **Decoder-Only Transformers**  _(p.639)_
  - [ ] GPT-1 Architecture and Generative Pretraining  _(p.640)_
  - [ ] GPT-2 and Zero-Shot Learning  _(p.642)_
  - [ ] GPT-3, In-Context Learning, One-Shot Learning, 
and Few-Shot Learning  _(p.643)_
  - [ ] Using GPT-2 to Generate Text  _(p.644)_
  - [ ] Using GPT-2 for Question Answering  _(p.646)_
  - [ ] Downloading and Running an Even Larger Model: Mistral-7B  _(p.647)_
- [ ] **Turning a Large Language Model into a Chatbot**  _(p.651)_
  - [ ] Fine-Tuning a Model for Chatting and Following 
Instructions Using SFT and RLHF  _(p.656)_
  - [ ] Direct Preference Optimization (DPO)  _(p.657)_
  - [ ] Fine-Tuning a Model Using the TRL Library  _(p.661)_
  - [ ] From a Chatbot Model to a Full Chatbot System  _(p.663)_
  - [ ] Model Context Protocol  _(p.666)_
  - [ ] Libraries and Tools  _(p.668)_
- [ ] **Encoder-Decoder Models**  _(p.669)_
- [ ] **Exercises**  _(p.671)_

## Chapter 16. Vision and Multimodal Transformers  (p.673)

- [ ] **Vision Transformers**  _(p.675)_
  - [ ] RNNs with Visual Attention  _(p.675)_
  - [ ] DETR: A CNN-Transformer Hybrid for Object Detection  _(p.676)_
  - [ ] The Original ViT  _(p.677)_
  - [ ] Data-Efficient Image Transformer  _(p.682)_
  - [ ] Pyramid Vision Transformer for Dense Prediction Tasks  _(p.683)_
  - [ ] The Swin Transformer: A Fast and Versatile ViT  _(p.685)_
  - [ ] DINO: Self-Supervised Visual Representation Learning  _(p.687)_
  - [ ] Other Major Vision Models and Techniques  _(p.690)_
- [ ] **Multimodal Transformers**  _(p.693)_
  - [ ] VideoBERT: A BERT Variant for Text plus Video  _(p.694)_
  - [ ] ViLBERT: A Dual-Stream Transformer for Text plus Image  _(p.697)_
  - [ ] CLIP: A Dual-Encoder Text plus Image Model Trained 
with Contrastive Pretraining  _(p.700)_
  - [ ] DALL·E: Generating Images from Text Prompts  _(p.705)_
  - [ ] Perceiver: Bridging High-Resolution Modalities with Latent Spaces  _(p.706)_
  - [ ] Perceiver IO: A Flexible Output Mechanism for the Perceiver  _(p.710)_
  - [ ] Flamingo: Open-Ended Visual Dialogue  _(p.712)_
  - [ ] BLIP and BLIP-2  _(p.714)_
- [ ] **Other Multimodal Models**  _(p.719)_
- [ ] **Exercises**  _(p.721)_

## Chapter 17. Speeding Up Transformers  (p.723)


## Chapter 18. Autoencoders, GANs, and Diffusion Models  (p.725)

- [ ] **Efficient Data Representations**  _(p.727)_
- [ ] **Performing PCA with an Undercomplete 
Linear Autoencoder**  _(p.729)_
- [ ] **Stacked Autoencoders**  _(p.730)_
  - [ ] Implementing a Stacked Autoencoder Using PyTorch  _(p.731)_
  - [ ] Visualizing the Reconstructions  _(p.732)_
  - [ ] Anomaly Detection Using Autoencoders  _(p.733)_
  - [ ] Visualizing the Fashion MNIST Dataset  _(p.734)_
  - [ ] Unsupervised Pretraining Using Stacked Autoencoders  _(p.735)_
  - [ ] Tying Weights  _(p.736)_
  - [ ] Training One Autoencoder at a Time  _(p.737)_
- [ ] **Convolutional Autoencoders**  _(p.738)_
- [ ] **Denoising Autoencoders**  _(p.740)_
- [ ] **Sparse Autoencoders**  _(p.741)_
- [ ] **Variational Autoencoders**  _(p.745)_
- [ ] **Generating Fashion MNIST Images**  _(p.749)_
  - [ ] Discrete Variational Autoencoders  _(p.750)_
- [ ] **Generative Adversarial Networks**  _(p.754)_
  - [ ] The Difficulties of Training GANs  _(p.758)_
- [ ] **Diffusion Models**  _(p.760)_
- [ ] **Exercises**  _(p.769)_

## Chapter 19. Reinforcement Learning  (p.771)

- [ ] **What Is Reinforcement Learning?**  _(p.772)_
- [ ] **Policy Gradients**  _(p.774)_
  - [ ] Introduction to the Gymnasium Library  _(p.776)_
  - [ ] Neural Network Policies  _(p.779)_
  - [ ] Evaluating Actions: The Credit Assignment Problem  _(p.782)_
  - [ ] Solving the CartPole Using Policy Gradients  _(p.783)_
- [ ] **Value-Based Methods**  _(p.786)_
  - [ ] Markov Decision Processes  _(p.786)_
  - [ ] Temporal Difference Learning  _(p.791)_
  - [ ] Q-Learning  _(p.792)_
  - [ ] Exploration Policies  _(p.794)_
  - [ ] Approximate Q-Learning and Deep Q-Learning  _(p.795)_
  - [ ] Implementing Deep Q-Learning  _(p.796)_
  - [ ] DQN Improvements  _(p.801)_
- [ ] **Actor-Critic Algorithms**  _(p.803)_
- [ ] **Mastering Atari Breakout Using the 
Stable-Baselines3 PPO Implementation**  _(p.808)_
- [ ] **Overview of Some Popular RL Algorithms**  _(p.812)_
- [ ] **Exercises**  _(p.815)_
- [ ] **Thank You!**  _(p.815)_
- [ ] **Linear Quantization**  _(p.832)_
- [ ] **Post-Training Quantization Using torch.ao.quantization**  _(p.835)_
- [ ] **Quantization-Aware Training (QAT)**  _(p.839)_
- [ ] **Quantizing LLMs Using the bitsandbytes Library**  _(p.840)_
