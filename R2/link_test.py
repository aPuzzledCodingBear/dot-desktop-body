"""Screen LPBF modulus uncertainty on the unchanged drive-link geometry."""
from pathlib import Path
import sys
import numpy as np
import csv
sys.path.insert(0,str(Path('..')/'stress'))
from fea import solve
with open('results/link.csv','w',newline='') as fp:
    w=csv.writer(fp,lineterminator='\n')
    w.writerow(['E_MPa','load']+Path('../stress/results/mesh.csv').read_text().splitlines()[0].split(','))
    for E in (60000,70000):
        for name,F in [('brake',[-33.22726,11200*.7/130]),('gravity',[14.48534,11.26409])]:
            for h in (.45,.32):
                a=solve(26,h,E,.33,np.array(F),'screen')
                w.writerow([E,name]+a)
                print(E,name,h,*a[6:10])
Path('results/screen.npz').rename('.scratch/last-field.npz')
