#!/usr/bin/env python3

import random

__PEOPLE__ = 6
__DRAWS__  = 12

def simulate( n=__PEOPLE__,  r=__DRAWS__ ):
  d = [0] * n
  for _ in range(r):
    q = random.randint(0, n-1)
    d[q] += 1
  return d

if __name__ == '__main__':

  drawn = simulate()
  print( drawn )
