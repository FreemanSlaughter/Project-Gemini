Status: Round 4, Exterior Zero to Lantern and Afterglow.

### [Spark / Unproved] Which way to string the ribbons

At fixed $b,c$, draw rows $x\bmod b$, columns $y\bmod c$.
Since $R=xc-by$, the symbol $(R/bc)$ factors into a row sign
and a column sign times a constant. Every unit rectangle has
positive product. No frustrated loops here, even after deleting
edges that fail the hit test.

Now pin $x,y$ instead and vary $b,c$ in fixed degree and lead
classes. In the short-symbol chain the outside signs are vertex
flips. The middle link leaves a rectangle with flux
$$
\left(\frac{b_1b_2}{c_1c_2}\right).
$$
On a complete unit rectangle a negative flux forces at least one
edge of each sign. The question is whether the short-square test
leaves any rectangles to walk around.

[Question] Before searching for cancellation, try a degree census
of this graph with edge weight the number of admissible $U$.
If most edges are isolated, glue several $x,y$ panels together
by using $(x,b)$ and $(y,c)$ as the vertices. The outer symbols
still cancel on every loop. Can the hit equations force positive
flux on all the surviving squares? That would tell us exactly
which arithmetic constraint undoes the ribbon trick.
