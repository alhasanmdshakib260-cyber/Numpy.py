from numpy import random
x = random.chisquare(df=2, size=(2, 3))
print(x)

from numpy import random
import matplotlib.pyplot as plt
import seaborn as sns
sns.displot(random.chisquare(df=1,size=1000),kind="kde")
plt.show()