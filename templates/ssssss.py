import re

t = "as tis cc cc    cc "
pat = r"(\b\w+\b) \1"
print(re.findall(pat,t))