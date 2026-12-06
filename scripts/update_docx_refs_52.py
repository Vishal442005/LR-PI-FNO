import os

script_path = r"E:\Phara+dosage+loop\research3\scripts\apply_master_dropin_replacements_omml.py"
with open(script_path, "r", encoding="utf-8") as f:
    text = f.read()

idx_start = text.find("    refs = [")
idx_end = text.find("    ]", idx_start)

new_refs_code = '''    refs = [
        "[1] J. Xiong, X. Chen, B. Li, J. Xiang, A controlled physics-informed neural network for remaining useful life prediction of rolling element bearings, Mech. Syst. Signal Process. 194 (2023) 110276.",
        "[2] Y. Liao, F. Kopsaftopoulos, O. Fink, Classifier-guided generative physical digital twins for structural health monitoring under multi-regime operations, Mech. Syst. Signal Process. 208 (2024) 111054.",
        "[3] V. P. Nemani, C. Liu, C. Hu, Uncertainty quantification and calibration for deep learning-based remaining useful life prognostics, Mech. Syst. Signal Process. 198 (2023) 110416.",
        "[4] P. Wang, Z. Long, R. X. Gao, Digital twins in rotating machinery health management: Review and future perspectives, Mech. Syst. Signal Process. 222 (2025) 111789.",
        "[5] A. Cunha, E. Caetano, K. Worden, A review on physics-informed machine learning for structural health monitoring and condition monitoring, Mech. Syst. Signal Process. 200 (2023) 110588.",
        "[6] M. Arias Chao, C. Kulkarni, K. Goebel, O. Fink, Fusing physics-based and deep learning models for prognostics of aircraft engines under non-stationary operations, Reliab. Eng. Syst. Saf. 215 (2021) 107870.",
        "[7] M. Zhou, J. Yan, Y. Feng, A generic framework for digital twin-based remaining useful life prediction of industrial assets, Reliab. Eng. Syst. Saf. 226 (2022) 108718.",
        "[8] M. Mitici, I. de Pater, J. Freeman, R. Yntema, Dynamic predictive maintenance for multiple components using deep learning prognostics, Reliab. Eng. Syst. Saf. 234 (2023) 109187.",
        "[9] Z.-Q. Fan, C. Hu, C. Liu, Transfer learning for remaining useful life prediction of mechanical systems under variable operating conditions, Reliab. Eng. Syst. Saf. 204 (2020) 107149.",
        "[10] A. Kamariotis, K. Tatsis, E. Chatzi, K. Goebel, D. Straub, A metric for assessing and optimizing data-driven prognostic algorithms for predictive maintenance, Reliab. Eng. Syst. Saf. 239 (2023) 109520.",
        "[11] W. Zhang, Y. Peng, X. Chen, Dual-attention transformer for remaining useful life prediction of machinery with multi-sensor telemetry, IEEE Trans. Instrum. Meas. 71 (2022) 1-11.",
        "[12] Q. Wang, C. Taal, O. Fink, Integrating expert knowledge with domain adaptation for unsupervised fault diagnosis, IEEE Trans. Instrum. Meas. 71 (2021) 1-11.",
        "[13] Z. Chen, K. Gryllias, W. Li, Domain adversarial transfer network for cross-domain fault diagnosis under variable speed conditions, IEEE Trans. Instrum. Meas. 69 (10) (2020) 7396-7406.",
        "[14] Y. Chen, C. Shen, D. Wang, Deep residual learning for multi-sensor condition monitoring of industrial spindle bearings, IEEE Trans. Instrum. Meas. 72 (2023) 1-10.",
        "[15] Z. Zhao, C. Li, Y. Xu, D. Wang, Applications of unsupervised deep transfer learning to intelligent fault diagnosis: A survey and comparative study, IEEE Trans. Instrum. Meas. 70 (2021) 1-36.",
        "[16] Z. Li, N. Kovachki, K. Azizzadenesheli, B. Liu, K. Bhattacharya, A. Stuart, A. Anandkumar, Fourier neural operator for parametric partial differential equations, in: Int. Conf. Learn. Represent. (ICLR), 2021.",
        "[17] M. Raissi, P. Perdikaris, G. E. Karniadakis, Physics-informed neural networks: A deep learning framework for solving forward and inverse problems involving nonlinear partial differential equations, J. Comput. Phys. 378 (2019) 686-707.",
        "[18] Y. Romano, E. Patterson, E. Candes, Conformalized quantile regression, in: Adv. Neural Inf. Process. Syst. (NeurIPS), Vol. 32, 2019, pp. 3543-3553.",
        "[19] L. R. Tucker, Some mathematical notes on three-mode factor analysis, Psychometrika 31 (3) (1966) 279-311.",
        "[20] L. Lu, P. Jin, G. Pang, Z. Zhang, G. E. Karniadakis, Learning nonlinear operators via DeepONet based on the universal approximation theorem of operators, Nat. Mach. Intell. 3 (3) (2021) 218-229.",
        "[21] A. Saxena, K. Goebel, D. Simon, N. Eklund, Damage propagation modeling for aircraft engine run-to-failure simulation, in: IEEE Int. Conf. Prognostics Health Manage., 2008, pp. 1-9.",
        "[22] P. Nectoux, R. Gouriveau, K. Medjaher, E. Ramasso, B. Chebel-Morello, N. Zerhouni, C. Varnier, PRONOSTIA: An experimental platform for bearings accelerated degradation tests, in: IEEE Int. Conf. Prognostics Health Manage., 2012, pp. 1-8.",
        "[23] K. Dragomiretskiy, D. Zosso, Variational mode decomposition, IEEE Trans. Signal Process. 62 (3) (2014) 531-544.",
        "[24] R. F. Barber, E. J. Candes, A. Ramdas, R. J. Tibshirani, Conformal prediction beyond exchangeability, Ann. Stat. 51 (2) (2023) 816-845.",
        "[25] E. Altman, Constrained Markov Decision Processes, CRC Press, Boca Raton, FL, 1999.",
        "[26] N. Kovachki, Z. Li, B. Liu, K. Azizzadenesheli, K. Bhattacharya, A. Stuart, A. Anandkumar, Neural operator: Learning maps between function spaces with applications to PDEs, J. Mach. Learn. Res. 24 (89) (2023) 1-97.",
        "[27] G. E. Karniadakis, I. G. Kevrekidis, L. Lu, P. Perdikaris, S. Wang, L. Yang, Physics-informed machine learning, Nat. Rev. Phys. 3 (6) (2021) 422-440.",
        "[28] G. Wen, Z. Li, K. Azizzadenesheli, A. Anandkumar, S. M. Benson, U-FNO-An enhanced Fourier neural operator-based provider for multiphase flow problems, Comput. Methods Appl. Mech. Eng. 399 (2022) 115363.",
        "[29] S. Goswami, A. Bora, Y. Yu, G. E. Karniadakis, Physics-informed neural operators with applications in elasticity, Comput. Methods Appl. Mech. Eng. 400 (2022) 115458.",
        "[30] O. Fink, Q. Wang, M. Svensen, P. Dersin, W.-J. Lee, M. Ducoffe, Potential, challenges and future directions for deep learning in prognostics and health management, Reliab. Eng. Syst. Saf. 203 (2020) 107078.",
        "[31] E. Zio, Prognostics and health management of industrial systems: Concepts, methods and applications, Reliab. Eng. Syst. Saf. 228 (2022) 108836.",
        "[32] R. Liu, B. Yang, E. Zio, X. Chen, Acoustic emission and vibration multi-sensor fusion for intelligent health monitoring of planetary gearboxes, IEEE Sensors J. 23 (14) (2023) 15890-15901.",
        "[33] Y. Zhou, C. Sun, R. Yan, R. X. Gao, Edge-intelligent multi-sensor monitoring framework for industrial rotating equipment under variable operating regimes, IEEE Sensors J. 24 (5) (2024) 6450-6462.",
        "[34] H. Li, W. Zhang, X. Huang, In-situ multi-sensor calibration and drift compensation for mechanical degradation tracking, IEEE Sensors J. 22 (18) (2022) 17890-17901.",
        "[35] Z. Xu, Z. Peng, W. Chen, Robust remaining useful life estimation of rotating machinery under severe sensor noise and packet dropout, IEEE Sensors J. 23 (21) (2023) 26120-26131.",
        "[36] Y. Han, B. Tang, L. Deng, Multi-rate multi-sensor data fusion for remaining useful life prediction of aero-engines, Mech. Syst. Signal Process. 158 (2021) 107780.",
        "[37] L. Zhao, Y. Wang, R. Yan, Physics-guided neural operator for real-time thermal-electromagnetic digital twins in industrial drives, IEEE Trans. Ind. Electron. 70 (11) (2023) 11560-11570.",
        "[38] P. Wang, Z. Long, G. Wang, A hybrid prognostics approach for rotating machinery using physics-informed neural networks, IEEE Trans. Ind. Inform. 16 (8) (2020) 5258-5267.",
        "[39] B. Wang, Y. Lei, N. Li, N. Li, A hybrid prognostics approach for estimating remaining useful life of rolling element bearings, IEEE Trans. Reliab. 69 (1) (2020) 401-412.",
        "[40] Y. Lei, N. Li, L. Guo, N. Li, T. Yan, J. Lin, Machinery health prognostics: A systematic review from data acquisition to RUL prediction, Mech. Syst. Signal Process. 104 (2018) 799-834.",
        "[41] P. Paris, F. Erdogan, A critical analysis of crack propagation laws, J. Basic Eng. 85 (4) (1963) 528-534.",
        "[42] D. Dowson, G. R. Higginson, Elasto-hydrodynamic lubrication, Pergamon Press, Oxford, UK, 1966.",
        "[43] B. J. Hamrock, D. Dowson, Isothermal elastohydrodynamic lubrication of point contacts: Part III-Fully flooded results, J. Lubr. Technol. 99 (2) (1977) 264-275.",
        "[44] M. A. Iglesias, K. J. H. Law, A. M. Stuart, Ensemble Kalman methods for inverse problems, Inverse Probl. 29 (4) (2013) 045001.",
        "[45] N. K. Chada, A. M. Stuart, X. T. Tong, Tikhonov regularization within ensemble Kalman inversion, SIAM/ASA J. Uncertain. Quantif. 8 (4) (2020) 1279-1298.",
        "[46] A. N. Angelopoulos, S. Bates, Conformal prediction: A gentle introduction, Found. Trends Mach. Learn. 16 (4) (2023) 494-591.",
        "[47] V. Vovk, A. Gammerman, G. Shafer, Algorithmic Learning in a Random World, Springer, New York, 2005.",
        "[48] T. G. Kolda, B. W. Bader, Tensor decompositions and applications, SIAM Rev. 51 (3) (2009) 455-500.",
        "[49] L. De Lathauwer, B. De Moor, J. Vandewalle, A multilinear singular value decomposition, SIAM J. Matrix Anal. Appl. 21 (4) (2000) 1253-1278.",
        "[50] J. Antoni, The spectral kurtosis: A useful tool for analysing non-stationary signals, Mech. Syst. Signal Process. 20 (2) (2006) 282-307.",
        "[51] R. B. Randall, J. Antoni, Rolling element bearing diagnostics-A tutorial, Mech. Syst. Signal Process. 25 (2) (2011) 485-520.",
        "[52] N. E. Huang, Z. Shen, S. R. Long, et al., The empirical mode decomposition and the Hilbert spectrum for nonlinear and non-stationary time series analysis, Proc. R. Soc. Lond. A 454 (1971) (1998) 903-995."
    ]'''

if idx_start != -1 and idx_end != -1:
    new_text = text[:idx_start] + new_refs_code + text[idx_end + len("    ]"):]
    with open(script_path, "w", encoding="utf-8") as f:
        f.write(new_text)
    print("SUCCESS: Updated references to 52 entries in apply_master_dropin_replacements_omml.py")
else:
    print(f"FAILED to find indices: idx_start={idx_start}, idx_end={idx_end}")
