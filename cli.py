#!/usr/bin/env python3
# (c) Anthropic PBC. All rights reserved. Use is subject to the Legal Agreements outlined here: https://code.claude.com/docs/en/legal-and-compliance.
# Version: 2.1.91
# Want to see the unminified source? We're hiring!
# https://job-boards.greenhouse.io/anthropic/jobs/4816199008

import sys
import weakref

# Equivalent of Object.create
def e95(proto):
    class Obj:
        pass
    obj = Obj()
    obj.__class__.__bases__ = (proto,) if proto else (object,)
    return obj

# Mocking JS Object methods
q_5 = type  # Approximation for getPrototypeOf
def hx6(obj, prop, desc):
    setattr(obj, prop, desc.get('value', desc.get('get')))
    return obj

zj7 = dir # Approximation for getOwnPropertyNames
def K_5(obj, prop):
    return getattr(obj, prop, None) # Approximation for getOwnPropertyDescriptor

Yj7 = hasattr # Approximation for Object.prototype.hasOwnProperty

def _j7_bind(q, A):
    return getattr(q, A)

__5 = None
z_5 = None

def w6(q, K=False, _=None):
    global __5, z_5
    z = q is not None and isinstance(q, object)
    if z:
        if K:
            if __5 is None: __5 = weakref.WeakKeyDictionary()
            Y = __5
        else:
            if z_5 is None: z_5 = weakref.WeakKeyDictionary()
            Y = z_5
        
        val = Y.get(q)
        if val: return val
    
    _ = e95(q_5(q)) if q is not None else {}
    
    if K or not q or not getattr(q, '__esModule', False):
        O = hx6(_, "default", {"value": q, "enumerable": True})
    else:
        O = _
        
    for A in zj7(q):
        if not Yj7(O, A):
            hx6(O, A, {
                "get": lambda A=A: _j7_bind(q, A),
                "enumerable": True
            })
            
    if z:
        Y[q] = O
    return O
