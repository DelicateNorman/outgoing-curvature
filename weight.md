# The real-axis estimate

For fixed $h$ and real $E$ the continued cutoffs agree on overlaps by the identity on the physical half-plane. Partition into the unit ball and shells $2^{j-1}<|x|\le 2^j$ for $j\ge1$. Let $Q_j$ be the corresponding projections, counting the ball as $j=0$. Use (1) with cutoff the larger ball on each block to obtain
$$
          \|Q_j(P-E-i0)^{-1}Q_k\|\le C2^{\max(j,k)}/h.
$$
The characteristic functions may also be inserted on the two sides of a smooth cutoff with twice this radius. Therefore the outgoing kernel on compactly supported inputs and outputs extends with weights as in (2), since
$$
   \sum_{j,k\ge0}2^{-a(j+k)}2^{\max(j,k)}
     \le 2\sum_{j\ge0}2^{-(a-1)j}
                           \sum_{k=0}^j 2^{-ak}<\infty.
$$
In fact this is a norm limit from above. At height $v>0$ above $E$, in a block of radius $R$ use (1) if $v\le ch/R$ and the physical bound $1/v$ otherwise. This gives the same summable majorant, while each fixed block converges in norm.

### Quantifiers

This proves a global weighted outgoing norm estimate and a proportional-width holomorphic bound for each fixed cutoff. It does not give a common strip constant independent of the cutoff radius by (1). We make no assertion of optimality at weight exponent one. The estimates apply to one explicit model with no trapping, as appropriate when testing an assumption about an end in isolation.
