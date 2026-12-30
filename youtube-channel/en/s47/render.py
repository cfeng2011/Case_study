import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+"/../sim")
from show import *; from rounds import *
Show(os.path.dirname(os.path.abspath(__file__)),[ALL["ellipse"]()]).cli()
