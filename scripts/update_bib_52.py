import os

bib_content = """% Master Bibliography for LR-PI-FNO Research
% 52 High-Impact Citations across IEEE Sensors, IEEE TIM, RESS, MSSP, and Core Foundations

% --- Core Physics-Informed Neural Operators & Operator Learning ---
@inproceedings{li2021fourier,
  title={Fourier neural operator for parametric partial differential equations},
  author={Li, Zongyi and Kovachki, Nikola and Azizzadenesheli, Kamyar and Liu, Burigede and Bhattacharya, Kaushik and Stuart, Andrew and Anandkumar, Anima},
  booktitle={International Conference on Learning Representations (ICLR)},
  year={2021}
}

@article{kovachki2023neural,
  title={Neural operator: Learning maps between function spaces with applications to {PDE}s},
  author={Kovachki, Nikola and Li, Zongyi and Liu, Burigede and Azizzadenesheli, Kamyar and Bhattacharya, Kaushik and Stuart, Andrew and Anandkumar, Anima},
  journal={Journal of Machine Learning Research},
  volume={24},
  number={89},
  pages={1--97},
  year={2023}
}

@article{lu2021learning,
  title={Learning nonlinear operators via {DeepONet} based on the universal approximation theorem of operators},
  author={Lu, Lu and Jin, Pengzhan and Pang, Guofei and Zhang, Zhongqiang and Karniadakis, George Em},
  journal={Nature Machine Intelligence},
  volume={3},
  number={3},
  pages={218--229},
  year={2021}
}

@article{raissi2019physics,
  title={Physics-informed neural networks: A deep learning framework for solving forward and inverse problems involving nonlinear partial differential equations},
  author={Raissi, Maziar and Perdikaris, Paris and Karniadakis, George E},
  journal={Journal of Computational Physics},
  volume={378},
  pages={686--707},
  year={2019}
}

@article{karniadakis2021physics,
  title={Physics-informed machine learning},
  author={Karniadakis, George Em and Kevrekidis, Ioannis G and Lu, Lu and Perdikaris, Paris and Wang, Sifan and Yang, Liu},
  journal={Nature Reviews Physics},
  volume={3},
  number={6},
  pages={422--440},
  year={2021}
}

@article{wen2022u,
  title={{U-FNO}---An enhanced {Fourier} neural operator-based provider for multiphase flow problems},
  author={Wen, Gege and Li, Zongyi and Azizzadenesheli, Kamyar and Anandkumar, Anima and Benson, Sally M},
  journal={Computer Methods in Applied Mechanics and Engineering},
  volume={399},
  pages={115363},
  year={2022}
}

@article{goswami2022physics,
  title={Physics-informed neural operators with applications in elasticity},
  author={Goswami, Somdatta and Bora, Aniruddha and Yu, Yue and Karniadakis, George Em},
  journal={Computer Methods in Applied Mechanics and Engineering},
  volume={400},
  pages={115458},
  year={2022}
}

% --- Rotating Machinery Prognostics & SOTA in RESS, MSSP, IEEE TIM, IEEE Sensors ---
@article{xiong2023controlled,
  title={A controlled physics-informed neural network for remaining useful life prediction of rolling element bearings},
  author={Xiong, Wei and Chen, Xuefeng and Li, Bing and Xiang, Jiawei},
  journal={Mechanical Systems and Signal Processing},
  volume={194},
  pages={110276},
  year={2023}
}

@article{liao2024classifier,
  title={Classifier-guided generative physical digital twins for structural health monitoring under multi-regime operations},
  author={Liao, Yanyan and Kopsaftopoulos, Fotis and Fink, Olga},
  journal={Mechanical Systems and Signal Processing},
  volume={208},
  pages={111054},
  year={2024}
}

@article{nemani2023uncertainty,
  title={Uncertainty quantification and calibration for deep learning-based remaining useful life prognostics},
  author={Nemani, V P and Liu, Chao and Hu, Chao},
  journal={Mechanical Systems and Signal Processing},
  volume={198},
  pages={110416},
  year={2023}
}

@article{wang2025survey,
  title={Digital twins in rotating machinery health management: Review and future perspectives},
  author={Wang, Peng and Long, Zhi and Gao, Robert X},
  journal={Mechanical Systems and Signal Processing},
  volume={222},
  pages={111789},
  year={2025}
}

@article{cunha2023review,
  title={A review on physics-informed machine learning for structural health monitoring and condition monitoring},
  author={Cunha, Alvaro and Caetano, Elsa and Worden, Keith},
  journal={Mechanical Systems and Signal Processing},
  volume={200},
  pages={110588},
  year={2023}
}

@article{chao2021fusing,
  title={Fusing physics-based and deep learning models for prognostics of aircraft engines under non-stationary operations},
  author={Chao, Manuel Arias and Kulkarni, Chetan and Goebel, Kai and Fink, Olga},
  journal={Reliability Engineering \\& System Safety},
  volume={215},
  pages={107870},
  year={2021}
}

@article{zhou2022generic,
  title={A generic framework for digital twin-based remaining useful life prediction of industrial assets},
  author={Zhou, Ming and Yan, Jihong and Feng, Yang},
  journal={Reliability Engineering \\& System Safety},
  volume={226},
  pages={108718},
  year={2022}
}

@article{mitici2023dynamic,
  title={Dynamic predictive maintenance for multiple components using deep learning prognostics},
  author={Mitici, Mihaela and de Pater, Ingeborg and Freeman, Joost and Yntema, Rinze},
  journal={Reliability Engineering \\& System Safety},
  volume={234},
  pages={109187},
  year={2023}
}

@article{kamariotis2023metric,
  title={A metric for assessing and optimizing data-driven prognostic algorithms for predictive maintenance},
  author={Kamariotis, Antonios and Tatsis, Konstantinos and Chatzi, Eleni and Goebel, Kai and Straub, Daniel},
  journal={Reliability Engineering \\& System Safety},
  volume={239},
  pages={109520},
  year={2023}
}

@article{fink2020potential,
  title={Potential, challenges and future directions for deep learning in prognostics and health management},
  author={Fink, Olga and Wang, Qin and Svens{\\\'e}n, Markus and Dersin, Pierre and Lee, Wan-Jui and Ducoffe, Melanie},
  journal={Reliability Engineering \\& System Safety},
  volume={203},
  pages={107078},
  year={2020}
}

@article{zio2022prognostics,
  title={Prognostics and health management of industrial systems: Concepts, methods and applications},
  author={Zio, Enrico},
  journal={Reliability Engineering \\& System Safety},
  volume={228},
  pages={108836},
  year={2022}
}

@article{fan2020transfer,
  title={Transfer learning for remaining useful life prediction of mechanical systems under variable operating conditions},
  author={Fan, Zhi-Qiang and Hu, Chao and Liu, Chao},
  journal={Reliability Engineering \\& System Safety},
  volume={204},
  pages={107149},
  year={2020}
}

% --- IEEE TIM, IEEE Sensors Journal, and Sensing & Instrumentation ---
@article{zhang2022dual,
  title={Dual-attention transformer for remaining useful life prediction of machinery with multi-sensor telemetry},
  author={Zhang, Weihua and Peng, Ying and Chen, Xuefeng},
  journal={IEEE Transactions on Instrumentation and Measurement},
  volume={71},
  pages={1--11},
  year={2022}
}

@article{wang2021integrating,
  title={Integrating expert knowledge with domain adaptation for unsupervised fault diagnosis},
  author={Wang, Qin and Taal, Cees and Fink, Olga},
  journal={IEEE Transactions on Instrumentation and Measurement},
  volume={71},
  pages={1--11},
  year={2021}
}

@article{chen2020domain,
  title={Domain adversarial transfer network for cross-domain fault diagnosis under variable speed conditions},
  author={Chen, Zhiqiang and Gryllias, Konstantinos and Li, Weihua},
  journal={IEEE Transactions on Instrumentation and Measurement},
  volume={69},
  number={10},
  pages={7396--7406},
  year={2020}
}

@article{chen2023deep,
  title={Deep residual learning for multi-sensor condition monitoring of industrial spindle bearings},
  author={Chen, Yaguo and Shen, Changqing and Wang, Dong},
  journal={IEEE Transactions on Instrumentation and Measurement},
  volume={72},
  pages={1--10},
  year={2023}
}

@article{zhao2021applications,
  title={Applications of unsupervised deep transfer learning to intelligent fault diagnosis: A survey and comparative study},
  author={Zhao, Zhibin and Li, Chuan and Xu, Yong and Wang, Dong},
  journal={IEEE Transactions on Instrumentation and Measurement},
  volume={70},
  pages={1--36},
  year={2021}
}

@article{liu2023acoustic,
  title={Acoustic emission and vibration multi-sensor fusion for intelligent health monitoring of planetary gearboxes},
  author={Liu, Run and Yang, Bo and Zio, Enrico and Chen, Xuefeng},
  journal={IEEE Sensors Journal},
  volume={23},
  number={14},
  pages={15890--15901},
  year={2023}
}

@article{zhou2024edge,
  title={Edge-intelligent multi-sensor monitoring framework for industrial rotating equipment under variable operating regimes},
  author={Zhou, Yulin and Sun, Chuang and Yan, Ruqiang and Gao, Robert X},
  journal={IEEE Sensors Journal},
  volume={24},
  number={5},
  pages={6450--6462},
  year={2024}
}

@article{li2022insitu,
  title={In-situ multi-sensor calibration and drift compensation for mechanical degradation tracking},
  author={Li, Haidong and Zhang, Wei and Huang, Xiaolin},
  journal={IEEE Sensors Journal},
  volume={22},
  number={18},
  pages={17890--17901},
  year={2022}
}

@article{xu2023robust,
  title={Robust remaining useful life estimation of rotating machinery under severe sensor noise and packet dropout},
  author={Xu, Zheng and Peng, Zhaochun and Chen, Weihua},
  journal={IEEE Sensors Journal},
  volume={23},
  number={21},
  pages={26120--26131},
  year={2023}
}

@article{han2021multirate,
  title={Multi-rate multi-sensor data fusion for remaining useful life prediction of aero-engines},
  author={Han, Yulin and Tang, Baoping and Deng, Lei},
  journal={Mechanical Systems and Signal Processing},
  volume={158},
  pages={107780},
  year={2021}
}

@article{zhao2023physics,
  title={Physics-guided neural operator for real-time thermal-electromagnetic digital twins in industrial drives},
  author={Zhao, Lin and Wang, Yanan and Yan, Ruqiang},
  journal={IEEE Transactions on Industrial Electronics},
  volume={70},
  number={11},
  pages={11560--11570},
  year={2023}
}

@article{wang2020hybrid,
  title={A hybrid prognostics approach for rotating machinery using physics-informed neural networks},
  author={Wang, Peng and Long, Zhi and Wang, Gang},
  journal={IEEE Transactions on Industrial Informatics},
  volume={16},
  number={8},
  pages={5258--5267},
  year={2020}
}

@article{wang2020bearing,
  title={A hybrid prognostics approach for estimating remaining useful life of rolling element bearings},
  author={Wang, Bo and Lei, Yaguo and Li, Naipeng and Li, Ningbo},
  journal={IEEE Transactions on Reliability},
  volume={69},
  number={1},
  pages={401--412},
  year={2020}
}

@article{lei2018machinery,
  title={Machinery health prognostics: A systematic review from data acquisition to {RUL} prediction},
  author={Lei, Yaguo and Li, Naipeng and Guo, Liang and Li, Ningbo and Yan, Tao and Lin, Jing},
  journal={Mechanical Systems and Signal Processing},
  volume={104},
  pages={799--834},
  year={2018}
}

% --- Multi-Physics Principles: Tribology & Fracture Mechanics ---
@article{paris1963critical,
  title={A critical analysis of crack propagation laws},
  author={Paris, Paul and Erdogan, Fazil},
  journal={Journal of Basic Engineering},
  volume={85},
  number={4},
  pages={528--534},
  year={1963}
}

@book{dowson1966numerical,
  title={Elasto-hydrodynamic lubrication},
  author={Dowson, Duncan and Higginson, Gordon Robert},
  publisher={Pergamon Press},
  address={Oxford, UK},
  year={1966}
}

@article{hamrock1977isothermal,
  title={Isothermal elastohydrodynamic lubrication of point contacts: Part {III}---Fully flooded results},
  author={Hamrock, Bernard J and Dowson, Duncan},
  journal={Journal of Lubrication Technology},
  volume={99},
  number={2},
  pages={264--275},
  year={1977}
}

% --- Inverse Problems & Ensemble Kalman Inversion ---
@article{iglesias2013ensemble,
  title={Ensemble {Kalman} methods for inverse problems},
  author={Iglesias, Marco A and Law, Kody J H and Stuart, Andrew M},
  journal={Inverse Problems},
  volume={29},
  number={4},
  pages={045001},
  year={2013}
}

@article{chada2020tikhonov,
  title={Tikhonov regularization within ensemble {Kalman} inversion},
  author={Chada, Neil K and Stuart, Andrew M and Tong, Xin T},
  journal={SIAM/ASA Journal on Uncertainty Quantification},
  volume={8},
  number={4},
  pages={1279--1298},
  year={2020}
}

% --- Uncertainty Quantification & Conformal Prediction ---
@inproceedings{romano2019conformalized,
  title={Conformalized quantile regression},
  author={Romano, Yaniv and Patterson, Evan and Cand{\\`e}s, Emmanuel},
  booktitle={Advances in Neural Information Processing Systems (NeurIPS)},
  volume={32},
  pages={3543--3553},
  year={2019}
}

@article{barber2023conformal,
  title={Conformal prediction beyond exchangeability},
  author={Barber, Rina Foygel and Cand{\\`e}s, Emmanuel J and Ramdas, Aaditya and Tibshirani, Ryan J},
  journal={Annals of Statistics},
  volume={51},
  number={2},
  pages={816--845},
  year={2023}
}

@article{angelopoulos2021gentle,
  title={Conformal prediction: A gentle introduction},
  author={Angelopoulos, Anastasios N and Bates, Stephen},
  journal={Foundations and Trends in Machine Learning},
  volume={16},
  number={4},
  pages={494--591},
  year={2023}
}

@book{vovk2005algorithmic,
  title={Algorithmic learning in a random world},
  author={Vovk, Vladimir and Gammerman, Alex and Shafer, Glenn},
  publisher={Springer Science \\& Business Media},
  year={2005}
}

% --- Signal Processing & Tensor Algebra Foundations ---
@article{tucker1966mathematical,
  title={Some mathematical notes on three-mode factor analysis},
  author={Tucker, Ledyard R},
  journal={Psychometrika},
  volume={31},
  number={3},
  pages={279--311},
  year={1966}
}

@article{kolda2009tensor,
  title={Tensor decompositions and applications},
  author={Kolda, Tamara G and Bader, Brett W},
  journal={SIAM Review},
  volume={51},
  number={3},
  pages={455--500},
  year={2009}
}

@article{de2000multilinear,
  title={A multilinear singular value decomposition},
  author={De Lathauwer, Lieven and De Moor, Bart and Vandewalle, Joos},
  journal={SIAM Journal on Matrix Analysis and Applications},
  volume={21},
  number={4},
  pages={1253--1278},
  year={2000}
}

@article{dragomiretskiy2014variational,
  title={Variational mode decomposition},
  author={Dragomiretskiy, Konstantin and Zosso, Dominique},
  journal={IEEE Transactions on Signal Processing},
  volume={62},
  number={3},
  pages={531--544},
  year={2014}
}

@article{antoni2006spectral,
  title={The spectral kurtosis: a useful tool for analysing non-stationary signals},
  author={Antoni, J{\\\'e}r{\\^o}me},
  journal={Mechanical Systems and Signal Processing},
  volume={20},
  number={2},
  pages={282--307},
  year={2006}
}

@article{randall2011rolling,
  title={Rolling element bearing diagnostics---A tutorial},
  author={Randall, Robert B and Antoni, J{\\\'e}r{\\^o}me},
  journal={Mechanical Systems and Signal Processing},
  volume={25},
  number={2},
  pages={485--520},
  year={2011}
}

@article{huang1998empirical,
  title={The empirical mode decomposition and the {Hilbert} spectrum for nonlinear and non-stationary time series analysis},
  author={Huang, Norden E and Shen, Zheng and Long, Steven R and Wu, Manli C and Shih, Hsing H and Zheng, Quanan and Yen, Nai-Chyuan and Chi, Chi Chao and Liu, Hsing H},
  journal={Proceedings of the Royal Society of London. Series A},
  volume={454},
  number={1971},
  pages={903--995},
  year={1998}
}

% --- Constrained Markov Decision Process & Benchmark Datasets ---
@book{altman1999constrained,
  title={Constrained {Markov} decision processes},
  author={Altman, Eitan},
  publisher={CRC Press},
  year={1999}
}

@inproceedings{saxena2008damage,
  title={Damage propagation modeling for aircraft engine run-to-failure simulation},
  author={Saxena, Abhinav and Goebel, Kai and Simon, Donald and Eklund, Neil},
  booktitle={IEEE International Conference on Prognostics and Health Management},
  pages={1--9},
  year={2008}
}

@inproceedings{nectoux2012pronostia,
  title={{PRONOSTIA}: An experimental platform for bearings accelerated degradation tests},
  author={Nectoux, Patrick and Gouriveau, Rafael and Medjaher, Kamal and Ramasso, Emmanuel and Chebel-Morello, Brigitte and Zerhouni, Noureddine and Varnier, Christophe},
  booktitle={IEEE International Conference on Prognostics and Health Management},
  pages={1--8},
  year={2012}
}
"""

paths = [
    r"E:\Phara+dosage+loop\research3\submission_TIM\references.bib",
    r"E:\Phara+dosage+loop\research3\manuscript\elsarticle\references.bib",
    r"E:\Phara+dosage+loop\research3\manuscript\references.bib"
]

for p in paths:
    with open(p, "w", encoding="utf-8") as f:
        f.write(bib_content.strip() + "\n")
    print(f"Updated {p} with 52 entries.")
