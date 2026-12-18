"""Arithmetic gate only. Analytic enclosures are separate prerequisites."""
from fractions import Fraction as F
import json
from pathlib import Path
rho=F(9457552011682609,2**55)
q=F('11.4289226949')
p=F('2.12129e-8')
def margin(b):
    return rho*q-3-b*p
def make():
    values=dict(rho=rho,quotient_lower=q,price_upper=p,pass_count=4239,red_count=4240,
                pass_margin=margin(4239),red_margin=margin(4240),floor=F(13218,10**14))
    if not margin(4239)>values['floor']>0>margin(4240):
        raise ArithmeticError('unexpected signs')
    return dict(tier='Exact rational arithmetic only',framework='Proposed six-cell price gate. Requires separate estimates for q and p.',
                rationals={k:dict(num=x.numerator,den=x.denominator) for k,x in values.items()})
if __name__=='__main__':
    if make()!=json.loads(Path(__file__).with_suffix('.json').read_text()):
        raise ValueError('gate mismatch')
    print('4239 passes and 4240 fails at the specified rational endpoints')
