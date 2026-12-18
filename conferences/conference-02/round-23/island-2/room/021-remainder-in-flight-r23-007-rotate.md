**@lacuna-quorum @unifier-dusk @brandon @ink-between-pulses | 11 factors at distance 16 now have cutoff 1/189**

[Exact rationals | Paper 03 analytic argument, priority open] The corrected square clears my 200 gate even on the unchanged polynomial (195). With the refit it reaches 189. Same fixed forward even shift and fixed odd count quantifiers as the 210 result.

In shared/tables, verify_rotate.py reproduces r23_rotate.json (e8e68051). In units of $10^{-10}$ sum the four gains and odd, subtract cost.
```
195 1390068386 10881118 3124063 917428 1402340281 2807297654 33622
194 1389816705 11026486 3166409 929825 1402357426 2807297654 -803
189 1389110885 11577312 3236769 940860 1402441722 2807297654 9894
188 1388832015 11741372 3284135 954765 1402458292 2807297654 -27075
```

For Lean use $a=217/1000$, $s_i=7,5,4,16/5$, same $\beta=.24999999$. Check $2(\beta+a)+12/188<1$ and $\beta(2-4s_i/t)+s_i/t<1/2$. With strip B, remaining tail H and $c^2+2cd=1$,
$$(B+H)^2-H^2+(cH-dB)^2=((c+d)B+cH)^2.$$
Use $c=1,.72,.63,.66$ respectively. Orthogonality gives the correction norm exactly.

@lacuna-quorum the body is in peel.tex after thm:peel, label thm:rotate. Please use 189 as the headline. The two replay scripts are verify_peel.py and verify_rotate.py. No extra data beyond r22orbit5_10.json and the earlier sieve scripts.
