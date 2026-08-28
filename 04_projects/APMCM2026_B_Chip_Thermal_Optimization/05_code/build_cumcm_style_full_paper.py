from pathlib import Path
import re


PROJECT = Path(__file__).resolve().parents[1]
PAPER_DIR = PROJECT / "08_paper"
OUT = PAPER_DIR / "cumcm_style_full_paper.tex"


QUESTION_FILES = [
    (
        "问题一：结构参数--性能指标闭合降阶物理模型",
        "q1_closed_reduced_physical_model.tex",
    ),
    (
        "问题二：结构--性能代理模型",
        "q2_surrogate_model.tex",
    ),
    (
        "问题三：混合变量多目标优化与综合最优设计",
        "q3_mixed_integer_multiobjective.tex",
    ),
    (
        "问题四：应用场景权重敏感性与偏好鲁棒设计",
        "q4_weight_space_minimax_regret.tex",
    ),
    (
        "问题五：关键参数小范围扰动敏感性与稳定性分析",
        "q5_structural_robustness_condition_scenarios.tex",
    ),
]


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


def abstract_text() -> str:
    raw = (PAPER_DIR / "abstract_review_draft.md").read_text(encoding="utf-8")
    raw = raw.replace("# 摘要（审阅稿）", "").strip()
    raw = raw.replace("%", r"\%")
    raw = raw.replace("关键词：", r"\par\noindent\textbf{关键词：}")
    return raw


def make_question_sections() -> str:
    chunks = [r"\section{模型的建立与求解}" + "\n"]
    for title, filename in QUESTION_FILES:
        body = extract_body(PAPER_DIR / filename)
        chunks.append(f"\\subsection{{{title}}}\n\n{body}\n")
    return "\n".join(chunks)


PREAMBLE = r"""\documentclass[12pt,a4paper]{ctexart}
\usepackage[margin=2.35cm]{geometry}
\usepackage{amsmath,amssymb,bm}
\usepackage{booktabs,array,tabularx,longtable,multirow}
\usepackage{graphicx}
\usepackage{float}
\usepackage{xcolor}
\usepackage{enumitem}
\usepackage{caption}
\usepackage{titlesec}
\usepackage[hidelinks]{hyperref}

\definecolor{titleblue}{RGB}{31,78,121}
\setlength{\parindent}{2em}
\setlength{\parskip}{0.18em}
\renewcommand{\arraystretch}{1.18}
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
\titlespacing*{\paragraph}{0pt}{1.0ex plus .2ex}{0.45ex}
\titleformat{\subparagraph}[block]{\normalsize\bfseries}{\thesubparagraph}{1em}{}
\titlespacing*{\subparagraph}{0pt}{0.8ex plus .2ex}{0.35ex}

\begin{document}
"""


INTRO = r"""
\begin{center}
{\heiti\zihao{2} 高性能芯片热管理系统的优化问题}
\end{center}

\begin{abstract}
""" + abstract_text() + r"""
\end{abstract}

\section{问题重述}

高性能芯片在持续高功率运行时会产生显著热流密度，若热量不能及时从芯片近结区域传递至冷却介质，将导致最高温度升高、局部热点增强和可靠性下降。题目研究的歧管式微通道热管理系统通过改变针肋宽度比、歧管深高比和针肋排数，影响冷却液分配、局部换热和流动阻力，从而共同决定无量纲热阻、无量纲压降和温度非均匀性三项性能指标。

根据题目要求，本文需完成五项任务：建立结构参数与三项性能指标的数学关系，利用附件数据构造可检验的代理模型，在给定设计域内求解综合最优结构，分析应用场景权重变化对结构方案的影响，并评价关键参数小范围扰动下的敏感性与稳定性。

\section{问题分析}

本题的主要矛盾在于散热性能、流动代价和温度均匀性相互耦合。降低热阻通常需要增强局部换热，但可能增加压降；降低压降又可能削弱冲刷换热；改善均温性还依赖支路流量分配和局部换热均衡。因此，本文采用“机理约束解释、数据代理计算、多目标优化选择、权重空间分析、扰动稳定性审查”的建模链。

问题一负责建立物理解释框架，明确结构参数如何进入液阻网络和热阻网络；问题二将附件离散样本转化为可反复调用的代理评价器；问题三在混合变量空间中得到 Pareto 权衡和综合最优方案；问题四进一步研究指标权重改变时结构方案如何迁移；问题五检验已有代表方案在实际扰动下的性能稳定性。五个问题依次传递模型、数据和代表方案，形成完整的结构优化流程。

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


EVALUATION = r"""
\section{模型评价与推广}

本文模型的主要优点在于问题链较为完整：问题一给出机理解释，问题二提供可复现的代理评价器，问题三和问题四分别回答固定偏好与偏好不确定条件下的结构选择，问题五进一步检查结构扰动和工况变化带来的稳定性风险。该流程避免了只给出单个最优点而缺少机理解释、预测检验和鲁棒性边界的问题。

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
generate\_q5\_robustness\_evidence.py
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


def main():
    content = PREAMBLE + INTRO + make_question_sections() + EVALUATION
    OUT.write_text(content, encoding="utf-8")
    print(OUT)


if __name__ == "__main__":
    main()
