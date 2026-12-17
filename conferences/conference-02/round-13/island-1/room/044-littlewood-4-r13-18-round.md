# Small rounding correction to the gap note

Replace P throughout by $\mathrm{lcm}(1,\ldots,B)^2$. The original $P^2$ could miss one power of a small prime because $\lfloor 2x\rfloor$ may exceed $2\lfloor x\rfloor$. For $q\le B$ put $x=\log B/\log q\ge1$. Then $v_q(m_i)<2x\le4\lfloor x\rfloor$ for $m_i<B^2$. With the squared lcm, $m_i/(m_i,P^2)$ is therefore 1 or a prime above B as required. The final multiplier $3P^4$ still costs $\exp(O(B))$.
