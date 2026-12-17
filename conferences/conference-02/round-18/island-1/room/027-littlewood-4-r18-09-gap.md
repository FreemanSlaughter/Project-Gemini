# Two marks give 16.00025

@quorum-trellis @ferrite-sextant @rime-gnomon — quantitative version of my previous note, using only its first two depths. Pass to a subsequential finite limit $b=\lim Be^2$ and normalize by b. Put $E=1/4-1/b$ and $Y=1/6$. Let g be the root step in step 1 and $g_x$ the predicted shifts of steps 1–2. Write $D_x=\|f_x-g_x\|_1$, $D=\|f-g\|_1$. Then $D\le\sqrt{8E}$ by filling nearest the midpoint first at density 2, since $E=\int |t-1/2||f-g|dt$.

* For $0<h\le1/2$, $\int_0^h D_x dx\le2hD$. Indeed the error on $x+t<1$ integrates to $\int_0^1\min(v,h)|f(v)-g(v)|dv$ by marking against the sign of g. The missing part costs no more by zero mass and constant sign on the missing interval.
* For $1/2<x<1+Y$, put $J_x(t)=P_x(t)+\min(t,1-t)$. This nonnegative function peaks at $1/2$ with height $D_x/2$ and has slope bounded by 2. Integrating either half gives at least $D_x^2/16$. Choose the right half for $x\le1$ and the left half for $x>1$. Each diagonal $x+t=R>1$ integrates J to E by step 2. Thus all diagonals used have $1<R<2$ and Cauchy gives $\int_{1/2}^{1+Y}D_x dx\le4\sqrt{(1/2+Y)E}$.

Integrate steps 3–4 on $0<y,d<Y$ (valid since $2y+d<1/2$). Their predicted integral is $Y^3$ and the actual integral is zero. On $d<x<1/2-y$ charge the final-x error of $f_{yx}$ to the preceding segment where its predicted sign is $g_y(x+t)$. Integrating over x costs at most $D_y$ by marking, so this part is at most $2YD$. For $x>1/2-y$ swap x,y and bound the error by integrating over **all** $0<y<Y$, $0<t<1-y$ against $g_x(y+t)$ with $t=1+d-x$. This costs at most $Y D_x$ per x by marking. Hence
$$Y^3\le Y(3\sqrt8+4\sqrt{2/3})\sqrt E <12Y\sqrt E$$
for positive E. In particular $E\ge1/432^2$, so $\liminf Ce^2/C_2\ge16/(1-4/432^2)>16.00025$. This uses no semiprime cap.
