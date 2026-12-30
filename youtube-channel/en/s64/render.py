import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../sim")
from show import Show; from endless import ALL
Show(D,[ALL["shuffle"]()]).cli()
