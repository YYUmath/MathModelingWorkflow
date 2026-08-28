from pathlib import Path
import re


PROJECT = Path(__file__).resolve().parents[1]
PAPER_DIR = PROJECT / "08_paper"
OUT = PAPER_DIR / "cumcm_style_excellent_structure_paper.tex"
ABSTRACT_OUT = PAPER_DIR / "abstract_excellent_structure_draft.md"


QUESTION_FILES = [
    (
        1,
        "问题一：结构参数--性能指标闭合降阶物理模型",
        "q1_closed_reduced_physical_model.tex",
    ),
    (
        2,
        "问题二：结构--性能代理模型",
        "q2_surrogate_model.tex",
    ),
    (
        3,
        "问题三：混合变量多目标优化与综合最优设计",
        "q3_mixed_integer_multiobjective.tex",
    ),
    (
        4,
        "问题四：应用场景权重敏感性与偏好鲁棒设计",
        "q4_weight_space_minimax_regret.tex",
    ),
    (
        5,
        "问题五：关键参数小范围扰动敏感性与稳定性分析",
        "q5_structural_robustness_condition_scenarios.tex",
    ),
]


ABSTRACT_MD = """# 摘要（国赛优秀论文结构增强版）

本文研究高性能芯片歧管式微通道热管理系统的结构优化问题。该系统的结构设计同时影响近结区域换热能力、冷却流动代价和芯片温度均匀性，三项性能指标之间存在明显制约。围绕针肋宽度比、歧管深高比和针肋排数三个关键结构参数，本文依次建立机理解释模型、结构--性能代理模型、混合变量多目标优化模型、权重空间偏好分析模型和扰动稳定性评价模型，形成由物理机理到结构推荐的完整求解过程。

针对问题一，为建立结构参数与性能指标之间的数学关系，本文首先依据质量守恒、能量守恒、流动阻力和分区热阻构建闭合降阶主模型；随后将针肋宽度比、歧管深高比和针肋排数分别嵌入换热面积、等效水力直径、分配层阻力和支路流量均匀性等中间物理量，并由流动网络、传热网络和温度离散度计算无量纲热阻、无量纲压降和温度非均匀性。结果表明，针肋宽度比和针肋排数体现换热强化与流动阻力增加之间的竞争，歧管深高比主要通过支路流量分配影响压降和均温性，且针肋排数应作为整数变量处理。

针对问题二，为获得可用于后续优化的结构--性能映射，本文首先对附件数据进行分布、趋势和交互效应分析；随后构造二次响应面、三次岭响应面和 RBF 岭代理模型并进行比较；最后采用重复交叉检验、留排数层检验和完整参数层留出检验评价预测能力。结果表明，三次岭响应面在解释性和预测稳定性之间取得较好折中；在严格分层检验下，热阻、压降和温度非均匀性的归一化均方根误差约为 6.73%、3.68% 和 6.95%，说明该模型可支持给定设计域内的结构搜索，但其外推结论必须受附件数据范围约束。

针对问题三，为在三项性能之间获得综合折中方案，本文以针肋宽度比和歧管深高比为连续变量、以针肋排数为整数变量，建立风险修正的混合变量三目标优化模型；随后按整数排数层搜索 Pareto 前沿，并利用归一化理想点距离筛选综合最优结构；最后通过网格加密和风险参数敏感性检验结果稳定性。结果得到综合最优结构为针肋宽度比 0.2175、歧管深高比 4.5、针肋排数 5，对应无量纲热阻 0.736848、无量纲压降 0.090311、温度非均匀性 0.779378；该方案位于奇数排数层，需保留补充验证要求。

针对问题四，为分析不同应用场景下指标权重变化对结构方案的影响，本文在权重单纯形内设置典型应用场景并遍历全权重空间，统计最优结构参数响应，并采用最小最大后悔准则给出偏好未知时的代表方案。结果显示，散热偏好增强时，最优结构倾向于较大的针肋宽度比和更多针肋排数；压降偏好增强时，结构倾向于较小针肋宽度比、较少排数和较大歧管深高比；而均温偏好则主要依靠中低排数下针肋宽度比与歧管深高比的配合。进一步地，为避免结论依赖单一权重设定，本文计算各候选方案在多场景下的最大后悔值，据此得到偏好鲁棒代表方案：针肋宽度比 0.225、歧管深高比 4.5、针肋排数 6，其最大后悔值为 0.345522，适用于权重偏好难以预先确定的场景。

针对问题五，为评价加工误差和工况波动对代表方案的影响，本文将针肋宽度比和歧管深高比定义为有界连续扰动变量，将针肋排数作为整数偏差场景，并依据问题一机理模型给出入口流量、入口温度和热源功率变化的条件性影响；随后计算局部敏感度和给定扰动半宽下的最坏退化率。结果表明，连续结构扰动首先放大压降风险；当扰动半宽为 3% 时，问题三综合最优方案与问题四偏好鲁棒方案的压降最坏退化率分别为 3.930% 和 4.184%，热阻和温度非均匀性的最坏退化均小于 0.43%；针肋排数偏离一个整数层级可使压降变化约 6.3%--6.8%，应作为独立的结构实施控制项。

综合来看，固定综合偏好下建议采用问题三综合最优方案；当应用偏好不确定且更重视热阻表现时，可采用问题四偏好鲁棒方案作为防御性折中。本文所有结构推荐均限定在附件支持的设计域内，特别是歧管深高比上界处的结果不能外推为“越深越好”，奇数排数和运行工况变化仍需补充高保真仿真或实验验证。

关键词：芯片热管理；歧管式微通道；代理模型；多目标优化；权重鲁棒性；扰动稳定性
"""


def latex_abstract() -> str:
    text = ABSTRACT_MD.replace("# 摘要（国赛优秀论文结构增强版）", "").strip()
    text = text.replace("%", r"\%")
    text = text.replace("关键词：", r"\par\noindent\textbf{关键词：}")
    return text


def extract_body(path: Path) -> str:
    text = path.read_text(encoding="utf-8")
    text = text.split(r"\begin{document}", 1)[1]
    text = text.rsplit(r"\end{document}", 1)[0]
    text = re.sub(r"\\maketitle\s*", "", text)
    text = re.sub(r"\\vspace\{[-0-9.]+em\}\s*", "", text)
    text = re.sub(
        r"\\begin\{center\}\s*\{\\Large\\bfseries.*?\}\s*\\end\{center\}\s*",
        "",
        text,
        flags=re.S,
    )
    text = downgrade_sections(text)
    return text.strip()


def downgrade_sections(text: str) -> str:
    placeholders = {
        r"\subsubsection": "@@@SUBSUBSECTION@@@",
        r"\subsection": "@@@SUBSECTION@@@",
        r"\section": "@@@SECTION@@@",
    }
    for old, new in placeholders.items():
        text = text.replace(old, new)
    text = text.replace("@@@SUBSUBSECTION@@@", r"\subparagraph")
    text = text.replace("@@@SUBSECTION@@@", r"\paragraph")
    text = text.replace("@@@SECTION@@@", r"\subsubsection")
    return text


PREAMBLE = r"""\documentclass[12pt,a4paper]{ctexart}
\usepackage[margin=2.05cm]{geometry}
\usepackage{amsmath,amssymb,bm}
\usepackage{booktabs,array,tabularx,longtable,multirow}
\usepackage{graphicx}
\usepackage{float}
\usepackage{xcolor}
\usepackage{enumitem}
\usepackage{caption}
\usepackage{titlesec}
\usepackage{tikz}
\usetikzlibrary{arrows.meta,positioning,shapes.geometric,fit,calc}
\usepackage[hidelinks]{hyperref}

\definecolor{titleblue}{RGB}{31,78,121}
\definecolor{flowblue}{RGB}{221,235,247}
\definecolor{flowgreen}{RGB}{226,239,218}
\definecolor{floworange}{RGB}{252,228,214}
\definecolor{flowgray}{RGB}{242,242,242}
\setlength{\parindent}{2em}
\setlength{\parskip}{0.10em}
\renewcommand{\arraystretch}{1.14}
\captionsetup{font=small,labelsep=quad}
\graphicspath{{../06_figures/}{04_projects/APMCM2026_B_Chip_Thermal_Optimization/06_figures/}}
\pagestyle{plain}
\setcounter{secnumdepth}{3}

\newcommand{\dd}{\mathrm{d}}
\newcommand{\Rey}{\mathrm{Re}}
\newcommand{\Pran}{\mathrm{Pr}}
\newcommand{\Rth}{R_{\mathrm{th}}}
\newcommand{\Dp}{\Delta p}
\newcommand{\NRMSE}{\mathrm{NRMSE}}
\newcommand{\RMSE}{\mathrm{RMSE}}
\newcommand{\MAE}{\mathrm{MAE}}

\ctexset{
  section = {format = \Large\bfseries\centering},
  subsection = {format = \large\bfseries},
  subsubsection = {format = \normalsize\bfseries}
}
\titleformat{\paragraph}[block]{\normalsize\bfseries}{\theparagraph}{1em}{}
\titlespacing*{\paragraph}{0pt}{0.9ex plus .2ex}{0.35ex}
\titleformat{\subparagraph}[block]{\normalsize\bfseries}{\thesubparagraph}{1em}{}
\titlespacing*{\subparagraph}{0pt}{0.7ex plus .2ex}{0.25ex}

\tikzset{
  flowbox/.style={draw=black!65, rounded corners=2pt, thick, align=center, minimum height=8mm, text width=2.7cm, inner sep=3pt, font=\small},
  flowdata/.style={flowbox, fill=flowgray},
  flowmodel/.style={flowbox, fill=flowblue},
  flowresult/.style={flowbox, fill=flowgreen},
  flowcheck/.style={flowbox, fill=floworange},
  flowdecision/.style={diamond, aspect=2.0, draw=black!65, thick, fill=floworange, align=center, inner sep=1pt, font=\small},
  flowarrow/.style={-Latex, thick, draw=black!70},
  flowlabel/.style={font=\scriptsize, align=center}
}

\newenvironment{paperalgo}[1]{%
\begin{table}[H]
\centering
\caption{#1}
\small
\begin{minipage}{0.94\linewidth}
\hrule
\vspace{0.35em}
}{%
\vspace{0.35em}
\hrule
\end{minipage}
\end{table}
}
\newcommand{\alginput}[1]{\noindent\textbf{输入：}#1\par}
\newcommand{\algoutput}[1]{\noindent\textbf{输出：}#1\par}
\newcommand{\algsep}{\vspace{0.25em}\hrule\vspace{0.35em}}
\newcommand{\algstep}[2]{\noindent\hangindent=4.2em\hangafter=1\textbf{Step#1：}#2\par}
\newcommand{\algjudge}[1]{\noindent\hangindent=4.2em\hangafter=1\textbf{判据：}#1\par}

\begin{document}
"""


OVERALL_FLOW = r"""
\begin{figure}[H]
\centering
\resizebox{\textwidth}{!}{%
\begin{tikzpicture}[node distance=7mm and 8mm]
\node[flowdata] (input) {题目资料\\结构参数\\性能指标};
\node[flowmodel, right=of input] (q1) {Q1 机理模型\\液阻网络\\热阻网络};
\node[flowmodel, right=of q1] (q2) {Q2 代理模型\\数据分析\\分层检验};
\node[flowmodel, right=of q2] (q3) {Q3 多目标优化\\Pareto 前沿\\综合最优};
\node[flowmodel, below=of q3] (q4) {Q4 权重空间\\场景最优\\最大后悔};
\node[flowcheck, left=of q4] (q5) {Q5 扰动分析\\敏感性\\最坏退化};
\node[flowresult, left=of q5] (out) {结构推荐\\适用范围\\验证边界};
\draw[flowarrow] (input) -- (q1);
\draw[flowarrow] (q1) -- node[flowlabel, above]{物理解释} (q2);
\draw[flowarrow] (q2) -- node[flowlabel, above]{性能预测} (q3);
\draw[flowarrow] (q3) -- node[flowlabel, right]{候选集} (q4);
\draw[flowarrow] (q4) -- node[flowlabel, below]{代表方案} (q5);
\draw[flowarrow] (q5) -- (out);
\draw[flowarrow] (q3.south west) -- node[flowlabel, left]{综合最优} (q5.north east);
\end{tikzpicture}}
\caption{全文建模思路与结果传递关系}
\label{fig:overall-route}
\end{figure}

图 \ref{fig:overall-route} 给出全文的主要模型关系。问题一提供结构参数影响三项性能的机理解释；问题二将附件样本转化为可用于结构搜索的数学映射；问题三在固定综合偏好下获得 Pareto 权衡与综合最优；问题四进一步研究应用场景权重变化对结构参数组合的影响；问题五对代表方案进行扰动稳定性检验，并给出最终推荐的适用范围。
"""


def intro_text() -> str:
    return r"""
\begin{center}
{\heiti\zihao{2} 高性能芯片热管理系统的优化问题}
\end{center}

\begin{abstract}
""" + latex_abstract() + r"""
\end{abstract}

\section{问题重述}

高性能芯片在持续高功率运行时会产生显著热流密度，若热量不能及时从芯片近结区域传递至冷却介质，将导致最高温度升高、局部热点增强和可靠性下降。题目研究的歧管式微通道热管理系统通过改变针肋宽度比、歧管深高比和针肋排数，影响冷却液分配、局部换热和流动阻力，从而共同决定无量纲热阻、无量纲压降和温度非均匀性三项性能指标。

根据题目要求，本文需完成五项任务：建立结构参数与三项性能指标的数学关系，利用附件数据构造可检验的代理模型，在给定设计域内求解综合最优结构，分析应用场景权重变化对结构方案的影响，并评价关键参数小范围扰动下的敏感性与稳定性。

\section{问题分析}

本题的主要矛盾在于散热性能、流动代价和温度均匀性相互耦合。降低热阻通常需要增强局部换热，但可能增加压降；降低压降又可能削弱冲刷换热；改善均温性还依赖支路流量分配和局部换热均衡。因此，本文采用“机理解释、数据建模、优化求解、场景分析、稳定性检验”的建模思路。

问题一负责建立物理解释框架，明确结构参数如何进入液阻网络和热阻网络；问题二将附件离散样本转化为可用于优化求解的结构--性能映射；问题三在混合变量空间中得到 Pareto 权衡和综合最优方案；问题四进一步研究指标权重改变时结构方案如何迁移；问题五检验已有代表方案在实际扰动下的性能稳定性。五个问题依次传递模型、数据和代表方案，形成完整的结构优化过程。

""" + OVERALL_FLOW + r"""

\section{模型假设}

为保证模型可计算并与附件数据边界一致，作如下假设：
\begin{enumerate}[label=(\arabic*)]
  \item 冷却液为稳态、不可压缩单相流体，在固定工况下物性参数视为常数。
  \item 芯片热源在问题一至问题四中按附件给定工况处理；若存在非均匀热源，可在分区热阻模型中替换对应热负荷。
  \item 针肋宽度比 $a$ 和歧管深高比 $b$ 为连续结构变量，针肋排数 $n$ 为整数结构变量。
  \item 问题二代理模型仅在附件数据支持域内使用，不对超出给定设计域的结构作外推判断。
  \item 三项性能指标 $R^*$、$\Delta p^*$、$U^*$ 均为越小越优，后续优化和权重评价均保持该方向一致。
  \item 问题五中制造误差只作为透明的小范围扰动场景，不等同于真实加工公差概率分布。
\end{enumerate}

\section{符号说明}

\begin{table}[H]
\centering
\caption{主要符号及含义}
\begin{tabularx}{0.92\linewidth}{cXc}
\toprule
符号 & 含义 & 说明\\
\midrule
$a$ & 针肋宽度比 & 连续结构变量\\
$b$ & 歧管深高比 & 连续结构变量\\
$n$ & 针肋排数 & 整数结构变量\\
$R^*$ & 无量纲热阻 & 越小越优\\
$\Delta p^*$ & 无量纲压降 & 越小越优\\
$U^*$ & 无量纲温度非均匀性 & 越小越优\\
$\bm x$ & 结构设计向量 & $\bm x=(a,b,n)^{\mathsf T}$\\
$\widehat{\bm y}$ & 代理模型预测性能向量 & 问题二输出\\
$\mathcal P$ & 风险修正 Pareto 候选集 & 问题三、四使用\\
$\bm w$ & 三指标权重向量 & $w_R+w_P+w_U=1$\\
$\rho$ & 连续结构扰动半宽 & 问题五使用\\
\bottomrule
\end{tabularx}
\end{table}

"""


FLOW_AND_ALGO = {
    1: r"""
\subsubsection{本问分析与求解思路}

\begin{figure}[H]
\centering
\resizebox{0.95\textwidth}{!}{%
\begin{tikzpicture}[node distance=8mm and 8mm]
\node[flowdata] (x) {结构参数\\$a,b,n$};
\node[flowmodel, right=of x] (geo) {等效几何\\面积\\水力直径};
\node[flowmodel, right=of geo] (hyd) {流动网络\\支路流量\\系统压降};
\node[flowmodel, right=of hyd] (thermal) {传热网络\\分区热阻\\表面温度};
\node[flowresult, right=of thermal] (idx) {性能指标\\$R^*,\Delta p^*,U^*$};
\draw[flowarrow] (x) -- (geo);
\draw[flowarrow] (geo) -- (hyd);
\draw[flowarrow] (hyd) -- (thermal);
\draw[flowarrow] (thermal) -- (idx);
\end{tikzpicture}}
\caption{问题一闭合降阶物理模型的计算流程}
\label{fig:q1-local-flow}
\end{figure}

图 \ref{fig:q1-local-flow} 用于说明问题一的建模主线：结构参数不是直接映射为性能指标，而是先改变等效几何和流动分配，再通过传热网络影响表面温度，最终形成三项性能指标。因此，后文所有子模型均服务于主模型 $\bm Y=\mathcal F(a,b,n;\bm\theta)$。
""",
    2: r"""
\subsubsection{本问分析与求解思路}

\begin{figure}[H]
\centering
\resizebox{0.95\textwidth}{!}{%
\begin{tikzpicture}[node distance=8mm and 8mm]
\node[flowdata] (data) {附件样本\\有针肋数据};
\node[flowmodel, right=of data] (pre) {数据处理\\分布与趋势};
\node[flowmodel, right=of pre] (cmp) {候选模型\\响应面\\RBF};
\node[flowcheck, right=of cmp] (val) {预测检验\\交叉验证\\分层留出};
\node[flowresult, right=of val] (out) {结构--性能映射\\传递至优化};
\draw[flowarrow] (data) -- (pre);
\draw[flowarrow] (pre) -- (cmp);
\draw[flowarrow] (cmp) -- (val);
\draw[flowarrow] (val) -- (out);
\end{tikzpicture}}
\caption{问题二代理模型建立与检验流程}
\label{fig:q2-local-flow}
\end{figure}

图 \ref{fig:q2-local-flow} 表明，本问先通过数据可视化识别非线性和交互效应，再比较候选模型并进行分层检验。该流程保证所选模型既能解释结构参数作用规律，又能为问题三的混合变量搜索提供可检验的性能预测。

\begin{paperalgo}{算法 1  代理模型拟合与分层检验}
\alginput{附件 2 有针肋样本，结构参数 $(a,b,n)$，性能指标 $(R^*,\Delta p^*,U^*)$。}
\algoutput{三次岭响应面 $\widehat{\bm y}(a,b,n)$、模型比较结果和分层预测误差。}
\algsep
\algstep{1}{数据筛选。剔除与有针肋结构拓扑不同的无针肋基线样本，保留同一结构族内的训练数据。}
\algstep{2}{变量标准化。对 $a,b,n$ 进行均值--标准差标准化，并绘制分布、箱型图和交互响应图，判断样本是否存在明显非线性和交互效应。}
\algstep{3}{候选模型拟合。分别建立二次响应面、三次岭响应面和 RBF 岭代理模型，得到三项性能指标的预测函数。}
\algstep{4}{分层检验。采用重复交叉验证、留排数层检验和完整参数层留出检验，计算各模型的预测误差。}
\algstep{5}{模型择优。综合预测误差、显式表达能力和交互解释能力，选择主代理模型并传递给后续优化。}
\algjudge{严格分层误差不过度放大，且模型形式能够服务后续多目标优化。}
\end{paperalgo}
""",
    3: r"""
\subsubsection{本问分析与求解思路}

\begin{figure}[H]
\centering
\resizebox{0.95\textwidth}{!}{%
\begin{tikzpicture}[node distance=8mm and 7mm]
\node[flowdata] (var) {决策变量\\$a,b,n$};
\node[flowmodel, right=of var] (obj) {风险修正\\三目标函数};
\node[flowmodel, right=of obj] (search) {整数分层\\网格搜索};
\node[flowcheck, right=of search] (pareto) {Pareto 筛选\\非支配解};
\node[flowresult, right=of pareto] (best) {理想点距离\\综合最优};
\draw[flowarrow] (var) -- (obj);
\draw[flowarrow] (obj) -- (search);
\draw[flowarrow] (search) -- (pareto);
\draw[flowarrow] (pareto) -- (best);
\end{tikzpicture}}
\caption{问题三混合变量多目标优化求解流程}
\label{fig:q3-local-flow}
\end{figure}

图 \ref{fig:q3-local-flow} 强调本问的两个关键点：一是针肋排数保持整数分层搜索，二是在未预先给定权重时先求 Pareto 权衡，再用归一化理想点距离选择综合方案，从而避免把任意权重混入问题三。

\begin{paperalgo}{算法 2  整数分层 Pareto 搜索与综合最优选择}
\alginput{代理模型 $\widehat{\bm y}$，设计域 $0.10\le a\le0.30$、$3.0\le b\le4.5$、$n\in\{2,\ldots,10\}$。}
\algoutput{风险修正 Pareto 候选集 $\mathcal P$ 和综合最优结构。}
\algsep
\algstep{1}{整数分层。固定一个整数排数 $n$，在连续变量 $(a,b)$ 平面上构造搜索网格。}
\algstep{2}{性能预测。调用问题二代理模型计算三项性能，并加入模型差异和奇数排数风险修正。}
\algstep{3}{非支配筛选。合并全部整数层候选，剔除被其他候选同时支配的结构，得到 Pareto 候选集。}
\algstep{4}{综合评价。对三项目标进行极差归一化，计算每个候选到理想点的距离。}
\algstep{5}{方案确定。选取距离最小的候选作为固定综合偏好下的代表方案。}
\algjudge{候选结构必须满足设计域约束和整数排数约束；综合方案须位于非支配候选集中。}
\end{paperalgo}
""",
    4: r"""
\subsubsection{本问分析与求解思路}

\begin{figure}[H]
\centering
\resizebox{0.95\textwidth}{!}{%
\begin{tikzpicture}[node distance=8mm and 7mm]
\node[flowdata] (p) {Pareto 候选集\\$\mathcal P$};
\node[flowdata, below=of p] (w) {应用场景\\权重向量};
\node[flowmodel, right=of p] (loss) {加权损失\\场景最优};
\node[flowmodel, right=of loss] (region) {全权重空间\\三参数响应};
\node[flowcheck, right=of region] (regret) {最大后悔\\偏好未知};
\node[flowresult, right=of regret] (robust) {偏好鲁棒\\代表方案};
\draw[flowarrow] (p) -- (loss);
\draw[flowarrow] (w.east) -| (loss.south);
\draw[flowarrow] (loss) -- (region);
\draw[flowarrow] (region) -- (regret);
\draw[flowarrow] (regret) -- (robust);
\end{tikzpicture}}
\caption{问题四权重空间分析与最小最大后悔求解流程}
\label{fig:q4-local-flow}
\end{figure}

图 \ref{fig:q4-local-flow} 说明，问题四并非重新寻找一个固定权重下的单点最优，而是考察权重变化如何改变三结构参数组合，并在偏好未知时利用最大后悔值选择防御性折中方案。

\begin{paperalgo}{算法 3  权重空间枚举与最小最大后悔求解}
\alginput{风险修正 Pareto 候选集 $\mathcal P$，权重单纯形 $\mathcal W$。}
\algoutput{典型场景最优结构、权重区域参数统计和偏好鲁棒方案。}
\algsep
\algstep{1}{指标同向化。对 $\mathcal P$ 中三项越小越优的性能指标进行统一归一化。}
\algstep{2}{场景求解。对代表性应用场景权重计算加权损失，确定各场景下的最优结构。}
\algstep{3}{权重枚举。在权重单纯形 $\mathcal W$ 内逐点枚举，记录每个权重下最优方案的 $a,b,n$。}
\algstep{4}{后悔计算。对每个候选方案，计算其相对于不同场景最优方案的后悔值。}
\algstep{5}{鲁棒选择。选取最大后悔值最小的候选，作为偏好未知时的防御性折中方案。}
\algjudge{权重只改变评价偏好，不改变候选集、代理模型和几何可行域。}
\end{paperalgo}
""",
    5: r"""
\subsubsection{本问分析与求解思路}

\begin{figure}[H]
\centering
\resizebox{0.95\textwidth}{!}{%
\begin{tikzpicture}[node distance=8mm and 7mm]
\node[flowdata] (design) {代表方案\\Q3 与 Q4};
\node[flowmodel, right=of design] (disturb) {扰动定义\\连续尺寸\\整数排数};
\node[flowmodel, right=of disturb] (prop) {扰动传播\\代理模型\\机理关系};
\node[flowcheck, right=of prop] (eval) {敏感性\\最坏退化};
\node[flowresult, right=of eval] (con) {稳定性结论\\控制重点};
\draw[flowarrow] (design) -- (disturb);
\draw[flowarrow] (disturb) -- (prop);
\draw[flowarrow] (prop) -- (eval);
\draw[flowarrow] (eval) -- (con);
\end{tikzpicture}}
\caption{问题五扰动敏感性与稳定性评价流程}
\label{fig:q5-local-flow}
\end{figure}

图 \ref{fig:q5-local-flow} 将结构扰动和工况变化分开处理：连续尺寸扰动和整数排数偏差用于定量评价，运行工况变化仅给出问题一模型支持的条件关系，从而避免虚构附件未提供的多工况数值。

\begin{paperalgo}{算法 4  扰动传播与最坏退化率计算}
\alginput{Q3 与 Q4 代表方案，连续扰动半宽 $\rho$，排数偏差集合 $\{n_0-1,n_0,n_0+1\}$。}
\algoutput{局部敏感度、最坏退化率和稳定性比较结论。}
\algsep
\algstep{1}{扰动集合构造。对 $a,b$ 构造有界连续扰动集合，并限制在问题二代理模型支持域内。}
\algstep{2}{性能重算。对每个扰动点调用代理模型，重新计算 $R^*$、$\Delta p^*$ 和 $U^*$。}
\algstep{3}{退化率计算。逐项比较扰动后性能与名义方案性能，得到给定扰动半宽下的最坏退化率。}
\algstep{4}{整数偏差分析。对 $n_0-1$ 和 $n_0+1$ 两个排数偏差场景分别计算性能变化。}
\algstep{5}{边界说明。结合入口流量、入口温度和热源功率的条件关系，给出稳定性结论和控制重点。}
\algjudge{只报告数据和模型支持的退化结果，不设置主观可靠性阈值。}
\end{paperalgo}
""",
}


EVALUATION = r"""
\section{模型评价与推广}

本文模型的主要优点在于问题链较为完整：问题一给出机理解释，问题二提供可复现的结构--性能映射，问题三和问题四分别回答固定偏好与偏好不确定条件下的结构选择，问题五进一步检查结构扰动和工况变化带来的稳定性风险。该流程避免了只给出单个最优点而缺少机理解释、预测检验和鲁棒性边界的问题。

模型的局限也较明确。第一，附件数据的设计域有限，特别是多个代表方案位于 $b=4.5$ 边界，因此深高比继续增大时的物理表现不能由现有代理模型外推。第二，问题二虽然采用严格分层检验评估预测能力，但奇数排数和边界附近结构仍存在跨层预测不确定性。第三，运行工况波动缺少多流量、多入口温度和多热源强度样本，本文只能给出基于问题一的条件性机理关系。

若进一步推广，可从三个方向改进：一是补充边界外和奇数排数层的高保真仿真，以提高代理模型在混合变量空间中的可靠性；二是将入口流量、入口温度和热源强度纳入联合结构--工况代理模型；三是结合真实加工公差数据，将问题五的确定性扰动分析扩展为概率可靠性分析。

\begin{thebibliography}{9}
\bibitem{hottrim} Hot-Trim: Thermal and Reliability Management for Commercial Multicore Processors Considering Workload Dependent Hot Spots.
\bibitem{manifold3d} Integrated manifold microchannels and near-junction cooling for enhanced thermal management in 3D heterogeneous packaging technology.
\bibitem{tsv} Design and intelligent optimization of TSV-based embedded microchannel heatsinks in 2.5D Packaging.
\end{thebibliography}

\appendix
\section{附录：主要代码与结果文件}

\begin{table}[H]
\centering
\caption{主要可复现文件}
\begin{tabularx}{0.95\linewidth}{lX}
\toprule
类别 & 文件\\
\midrule
代码 &
\begin{tabular}[t]{@{}l@{}}
run\_stage6\_8\_feasibility.py\\
generate\_q5\_robustness\_evidence.py\\
build\_excellent\_structure\_paper.py
\end{tabular}\\
问题二结果 &
\begin{tabular}[t]{@{}l@{}}
q2\_fit\_prediction\_metrics.csv\\
q2\_interaction\_strength\_summary.csv
\end{tabular}\\
问题三结果 &
\begin{tabular}[t]{@{}l@{}}
q3\_selected\_designs.csv\\
q3\_risk\_adjusted\_pareto.csv
\end{tabular}\\
问题四结果 &
\begin{tabular}[t]{@{}l@{}}
q4\_weight\_regions.csv\\
q4\_representative\_designs.csv
\end{tabular}\\
问题五结果 &
\begin{tabular}[t]{@{}l@{}}
q5\_final\_sensitivity\_indices.csv\\
q5\_final\_worstcase\_stability.csv
\end{tabular}\\
\bottomrule
\end{tabularx}
\end{table}

\end{document}
"""


def make_question_sections() -> str:
    chunks = [r"\section{模型的建立与求解}" + "\n"]
    for qid, title, filename in QUESTION_FILES:
        body = extract_body(PAPER_DIR / filename)
        chunks.append(
            f"\\subsection{{{title}}}\n\n"
            f"{FLOW_AND_ALGO[qid]}\n\n"
            f"{body}\n"
        )
    return "\n".join(chunks)


def main() -> None:
    ABSTRACT_OUT.write_text(ABSTRACT_MD, encoding="utf-8")
    content = PREAMBLE + intro_text() + make_question_sections() + EVALUATION
    OUT.write_text(content, encoding="utf-8")
    print(OUT)
    print(ABSTRACT_OUT)


if __name__ == "__main__":
    main()
