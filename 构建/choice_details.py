# -*- coding: utf-8 -*-
"""Per-option explanations for the 2024A/2025 QM exam choices."""

choice_details_2025 = {
"1": r'''<div class="opt-detail">
<div class="opt-row"><span class="opt-key">A</span><div>正确。波函数是希尔伯特空间中的态矢量，\(|\psi\rangle\) 是态本身。</div></div>
<div class="opt-row"><span class="opt-key">B</span><div>正确。可观测量对应厄米算符；测量值必须是实数。</div></div>
<div class="opt-row"><span class="opt-key">C</span><div>正确。确定值态由该厄米算符的本征函数表示；若本征值简并，则对应本征子空间中的任意归一化矢量。</div></div>
<div class="opt-row picked"><span class="opt-key">D</span><div>错误，本题选 D。厄米算符的本征值必为实数，不可能是复数。</div></div>
</div>''',
"2": r'''<div class="opt-detail">
<div class="opt-row"><span class="opt-key">A</span><div>若 \(A=1/\sqrt5\)，则 \(|A|^2(4^2+3^2)=25/5=5\ne1\)，不归一。</div></div>
<div class="opt-row picked"><span class="opt-key">B</span><div>\(A=1/5\) 时 \(|A|^2(16+9)=25/25=1\)，正确。</div></div>
<div class="opt-row"><span class="opt-key">C</span><div>若 \(A=1/\sqrt3\)，归一化积分为 \(25/3\)，不等 1。</div></div>
<div class="opt-row"><span class="opt-key">D</span><div>若 \(A=1/3\)，归一化积分为 \(25/9\)，不等 1。</div></div>
</div>''',
"3": r'''<div class="opt-detail">
<div class="opt-row"><span class="opt-key">A</span><div>这是<b>一维</b>谐振子的能级 \(E_n=(n+\frac12)\hbar\omega\)；三维有三个方向，少了两个 \(\frac12\hbar\omega\)。</div></div>
<div class="opt-row"><span class="opt-key">B</span><div>只给一个基态零点能，系数不对。</div></div>
<div class="opt-row picked"><span class="opt-key">C</span><div>正确：\(H=H_x+H_y+H_z\)，\(E=\hbar\omega[(n_x+\frac12)+(n_y+\frac12)+(n_z+\frac12)]=(n+\frac32)\hbar\omega\)。</div></div>
<div class="opt-row"><span class="opt-key">D</span><div>零点能应为 \(3\times\frac12=\frac32\)，不是 \(2\)。</div></div>
</div>''',
"4": r'''<div class="opt-detail">
<div class="opt-row"><span class="opt-key">A</span><div>\(R\) 是氢原子（\(Z=1\)）的值，未反映核电荷数。</div></div>
<div class="opt-row"><span class="opt-key">B</span><div>\(ZR\) 是一次方标度；能量中 Coulomb 耦合平方，应该按 \(Z^2\)。</div></div>
<div class="opt-row picked"><span class="opt-key">C</span><div>正确：\(V=-Ze^2/(4\pi\epsilon_0r)\)，故 \(E_n(Z)=Z^2E_n(1)\)，\(R(Z)=Z^2R\)。</div></div>
<div class="opt-row"><span class="opt-key">D</span><div>多乘了 2；Rydberg 标度中不含这个因子。</div></div>
</div>''',
"5": r'''<div class="opt-detail">
<div class="opt-row"><span class="opt-key">A</span><div>正确：Pauli 矩阵满足 \([\sigma_i,\sigma_j]=2i\epsilon_{ijk}\sigma_k\)，取 \(i=1,j=2\) 得 \(2i\sigma_3\)。</div></div>
<div class="opt-row"><span class="opt-key">B</span><div>正确：\([L_x,z]=[y p_z-z p_y,z]=-i\hbar y\)。</div></div>
<div class="opt-row"><span class="opt-key">C</span><div>正确：\([L_x,p_z]=[y p_z-z p_y,p_z]=-i\hbar p_y\)。</div></div>
<div class="opt-row picked"><span class="opt-key">D</span><div>错误，本题选 D。标准关系为 \([L_x,L_z]=-i\hbar L_y\)，选项符号写成了正号。</div></div>
</div>''',
"6": r'''<div class="opt-detail">
<div class="opt-row"><span class="opt-key">A</span><div>这是 \(s=1,m=0\) 的三重态，交换粒子后对称。</div></div>
<div class="opt-row picked"><span class="opt-key">B</span><div>正确：单态 \(s=0,m=0\) 为反对称组合 \(\frac1{\sqrt2}(|\uparrow\downarrow\rangle-|\downarrow\uparrow\rangle)\)。</div></div>
<div class="opt-row"><span class="opt-key">C</span><div>\(|\uparrow\uparrow\rangle\) 是 \(s=1,m=1\) 的三重态。</div></div>
<div class="opt-row"><span class="opt-key">D</span><div>\(|\downarrow\downarrow\rangle\) 是 \(s=1,m=-1\) 的三重态。</div></div>
</div>''',
"7": r'''<div class="opt-detail">
<div class="opt-row"><span class="opt-key">A</span><div>精细结构来自相对论动能修正、自旋–轨道耦合和 Darwin 项，是微扰（或 Dirac 展开）。</div></div>
<div class="opt-row"><span class="opt-key">B</span><div>超精细结构来自核自旋与电子自旋的耦合，是微扰。</div></div>
<div class="opt-row picked"><span class="opt-key">C</span><div>正确：Bohr 能级是 Coulomb 中心势的精确解，不需要微扰论。</div></div>
<div class="opt-row"><span class="opt-key">D</span><div>弱场 Zeeman 效应是把 \(-\mu\cdot B\) 当微扰。</div></div>
</div>''',
"8": r'''<div class="opt-detail">
<div class="opt-row"><span class="opt-key">A</span><div>允许：电偶极矩阵元一般允许 \(\Delta m=\pm1\)。</div></div>
<div class="opt-row"><span class="opt-key">B</span><div>允许：\(\Delta m=0\) 也是允许的（例如沿量子轴偏振）。</div></div>
<div class="opt-row"><span class="opt-key">C</span><div>允许：\(\Delta l=\pm1\) 是宇称要求。</div></div>
<div class="opt-row picked"><span class="opt-key">D</span><div>错误，本题选 D。\(\Delta l=0\) 时 \(\langle l|r|l\rangle\) 的宇称积分是奇函数积分，必为零。</div></div>
</div>''',
"9": r'''<div class="opt-detail">
<div class="opt-row picked"><span class="opt-key">A</span><div>正确：\(P(S_z=+\hbar/2)=|\sqrt{1/3}|^2=1/3\)，\(P(S_z=-\hbar/2)=|\sqrt{2/3}|^2=2/3\)。</div></div>
<div class="opt-row"><span class="opt-key">B</span><div>把概率幅（\(\sqrt{1/3}\)）误当成了概率；概率必须取模平方。</div></div>
<div class="opt-row"><span class="opt-key">C</span><div>本征值应是 \(\pm\hbar/2\)，不是 \(\pm\hbar\)。</div></div>
<div class="opt-row"><span class="opt-key">D</span><div>既把本征值写成 \(\pm\hbar\)，又把概率幅当概率。</div></div>
</div>''',
"10": r'''<div class="opt-detail">
<div class="opt-row"><span class="opt-key">A</span><div>这是 Ehrenfest 定理的动量方程：\(\frac{d\langle p\rangle}{dt}=-\langle\partial_xV\rangle\)。</div></div>
<div class="opt-row"><span class="opt-key">B</span><div>这是 Ehrenfest 定理的速度方程：\(\frac{d\langle x\rangle}{dt}=\langle p\rangle/m\)。</div></div>
<div class="opt-row"><span class="opt-key">C</span><div>角动量 Ehrenfest 方程：\(\frac{d\langle L\rangle}{dt}=\langle r\times F\rangle=-\langle r\times\nabla V\rangle\)；中心势下右端为零。</div></div>
<div class="opt-row picked"><span class="opt-key">D</span><div>错误，本题选 D。正确含时方程为 \(i\hbar\partial_t\psi=H\psi\)；选项多了一个负号。</div></div>
</div>''',
}

choice_details_2024 = {
"1": r'''<div class="opt-detail">
<div class="opt-row"><span class="opt-key">A</span><div>若 \(A=1/\sqrt5\)，归一化积分 \(=25/5=5\ne1\)。</div></div>
<div class="opt-row picked"><span class="opt-key">B</span><div>\(A=1/5\)：\(|A|^2(3^2+4^2)=25/25=1\)，正确。</div></div>
<div class="opt-row"><span class="opt-key">C</span><div>若 \(A=1/\sqrt3\)，积分 \(=25/3\ne1\)。</div></div>
<div class="opt-row"><span class="opt-key">D</span><div>若 \(A=1/3\)，积分 \(=25/9\ne1\)。</div></div>
</div>''',
"2": r'''<div class="opt-detail">
<div class="opt-row"><span class="opt-key">A</span><div>\(12/25\) 少了一个交叉项因子 2：\(\langle x\rangle=2c_0c_1x_{01}\cos\omega t\)。</div></div>
<div class="opt-row"><span class="opt-key">B</span><div>相位应是 \(\cos\omega t\)，不是 \(\sin\omega t\)。</div></div>
<div class="opt-row picked"><span class="opt-key">C</span><div>正确：\(c_0=3/5,c_1=4/5\)，\(x_{01}=\sqrt{\hbar/(2m\omega)}\)，\(\langle x\rangle=2(12/25)x_{01}\cos\omega t=\frac{24}{25}\sqrt{\hbar/(2m\omega)}\cos\omega t\)。</div></div>
<div class="opt-row"><span class="opt-key">D</span><div>既用了错误的相位 \(\sin\)，系数也应对应为 \(24/25\)。</div></div>
</div>''',
"3": r'''<div class="opt-detail">
<div class="opt-row"><span class="opt-key">A</span><div>这是三维问题中的一维能级形式，少了另外两个方向的零点能。</div></div>
<div class="opt-row"><span class="opt-key">B</span><div>系数和零点能都不对。</div></div>
<div class="opt-row picked"><span class="opt-key">C</span><div>正确：\(E=(n_x+n_y+n_z+\frac32)\hbar\omega=(n+\frac32)\hbar\omega\)。</div></div>
<div class="opt-row"><span class="opt-key">D</span><div>零点能应为 \(\frac32\hbar\omega\)，不是 \(2\hbar\omega\)。</div></div>
</div>''',
"4": r'''<div class="opt-detail">
<div class="opt-row"><span class="opt-key">A</span><div>未计入核电荷数 \(Z\)。</div></div>
<div class="opt-row"><span class="opt-key">B</span><div>线性 \(Z\) 不对；Coulomb 耦合一阶、能量二阶。</div></div>
<div class="opt-row picked"><span class="opt-key">C</span><div>正确：\(E_n(Z)=Z^2E_n(1)\)。</div></div>
<div class="opt-row"><span class="opt-key">D</span><div>多乘了 2；标度因子是 \(Z^2\) 不是 \(2Z\)。</div></div>
</div>''',
"5": r'''<div class="opt-detail">
<div class="opt-row"><span class="opt-key">A</span><div>正确：\(r^2\) 是转动标量，\([L_z,r^2]=0\)。</div></div>
<div class="opt-row"><span class="opt-key">B</span><div>正确：\([L_x,y]=[y p_z-z p_y,y]=-[z p_y,y]=-z[p_y,y]=i\hbar z\)。</div></div>
<div class="opt-row"><span class="opt-key">C</span><div>正确：\([L_x,p_y]=[y p_z-z p_y,p_y]=y[p_z,p_y]+[y,p_y]p_z=i\hbar p_z\)。</div></div>
<div class="opt-row picked"><span class="opt-key">D</span><div>错误，本题选 D。标准关系为 \([L_x,L_y]=i\hbar L_z\)，选项多了负号。</div></div>
</div>''',
"6": r'''<div class="opt-detail">
<div class="opt-row picked"><span class="opt-key">A</span><div>正确：普通可见光光源以自发辐射为主。</div></div>
<div class="opt-row"><span class="opt-key">B</span><div>热激发发射不是这种二能级跃迁过程的标准分类；热平衡下吸收和受激过程都可用黑体谱描述。</div></div>
<div class="opt-row"><span class="opt-key">C</span><div>受激发射需要粒子数反转和入射光子诱导；普通光源不满足。</div></div>
<div class="opt-row"><span class="opt-key">D</span><div>吸收不是发射过程，不能“占主导地发射可见光”。</div></div>
</div>''',
"7": r'''<div class="opt-detail">
<div class="opt-row"><span class="opt-key">A</span><div>本征方程 \((1-\lambda)^2-1=0\)，根为 \(0,2\)；\(\lambda=\epsilon\) 不是根。</div></div>
<div class="opt-row"><span class="opt-key">B</span><div>\(\sqrt2\epsilon\) 不是该矩阵的本征值。</div></div>
<div class="opt-row picked"><span class="opt-key">C</span><div>正确：矩阵 \(\epsilon\begin{pmatrix}1&-1\\-1&1\end{pmatrix}\)，本征值 \(0,2\epsilon\)，非零者 \(2\epsilon\)。</div></div>
<div class="opt-row"><span class="opt-key">D</span><div>\(2\sqrt2\epsilon\) 不对；\(\sqrt2\) 不会同时出现在这里。</div></div>
</div>''',
"8": r'''<div class="opt-detail">
<div class="opt-row"><span class="opt-key">A</span><div>基态 \(a_0^2\) 远小于 3；积分结果不是这个。</div></div>
<div class="opt-row"><span class="opt-key">B</span><div>\(2a_0^2\) 也不对。</div></div>
<div class="opt-row picked"><span class="opt-key">C</span><div>正确：\(\langle r^2\rangle=4\pi\int_0^\infty r^2\cdot r^2|\psi_{100}|^2dr=4a_0^{-3}\int r^4e^{-2r/a_0}dr=3a_0^2\)。</div></div>
<div class="opt-row"><span class="opt-key">D</span><div>\(4a_0^2\) 是常见误算，实际系数为 3。</div></div>
</div>''',
"9": r'''<div class="opt-detail">
<div class="opt-row"><span class="opt-key">A</span><div>相对论修正来自 \(p^4\) 项，贡献的是精细结构，不是超精细结构。</div></div>
<div class="opt-row"><span class="opt-key">B</span><div>电子自旋–轨道耦合贡献精细结构。</div></div>
<div class="opt-row picked"><span class="opt-key">C</span><div>正确：电子自旋与核自旋的磁偶极–磁偶极耦合（自旋–自旋）给出超精细结构。</div></div>
<div class="opt-row"><span class="opt-key">D</span><div>轨道–轨道不是这里的超精细机制；超精细涉及核自旋。</div></div>
</div>''',
"10": r'''<div class="opt-detail">
<div class="opt-row"><span class="opt-key">A</span><div>正确形式：\(\frac{d\langle p\rangle}{dt}=-\langle\partial_xV\rangle\)。</div></div>
<div class="opt-row"><span class="opt-key">B</span><div>正确形式：\(\frac{d\langle x\rangle}{dt}=\langle p\rangle/m\)。</div></div>
<div class="opt-row"><span class="opt-key">C</span><div>正确形式：\(\frac{d\langle L\rangle}{dt}=-\langle r\times\nabla V\rangle\)。</div></div>
<div class="opt-row picked"><span class="opt-key">D</span><div>错误，本题选 D。正确 TDSE 是 \(i\hbar\partial_t\psi=H\psi\)；D 写成 \(-i\hbar\)。</div></div>
</div>''',
}
