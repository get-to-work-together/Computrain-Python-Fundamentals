from keyword import kwlist, softkwlist

import builtins
import sys

print('Keywords ---------------------------')

for keyword in sorted(kwlist):
    print(keyword)

print('\nSoft Keywords ---------------------------')

for keyword in sorted(softkwlist):
    print(keyword)

print('\nBuilt-ins ---------------------------')

# for name in sorted(dir(builtins)):
#     print(name)

for k, v in dict(globals()).items():
    if str(v).startswith('<built-in function'):
        print(f'{k:20} {type(v)} : {repr(v)[:60]}')

print('\nStandard Library ---------------------------')

for name in sorted(sys.stdlib_module_names):
    print(name)

print('\nVariables ---------------------------')

for k, v in dict(globals()).items():
    if not k.startswith('__') and not str(v).startswith('<'):
        print(f'{k:20} {type(v)} : {repr(v)[:60]}')

print('\nInspect ---------------------------')

import inspect
frame = inspect.currentframe().f_back or inspect.currentframe()
for name, val in list(frame.f_locals.items()):
    print(name)
