"""英文版：设置语言后导出 lib 的全部内容。"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+"/..")
import lib
lib.BRAND,lib.TAG,lib.CUE,lib.XLAB,lib.LANG="Gut vs Math","Guess first. Then check.","This is Gut","simulated runs (log scale) →","en"
from lib import *
