"""
1. movie , director  ==> join  
2. drop   ==> extra col / row  
3. find  top 10  director  ==> movie count 

"""

import  pandas as pd 

"""movies = pd.read_csv("movies.csv")
directors = pd.read_csv("directors.csv")

movies =movies.drop(columns="Unnamed: 0")
directors=directors.drop(columns="Unnamed: 0")


df=pd.merge(
    movies,
    directors,
    left_on="director_id", 
    right_on="id",
    how="left"
)
print(df.head())
# print(movies.head())
# print(directors.head())

top_10_directors = df.groupby("director_name")["title"].count().sort_values(ascending=False).head(10)
print(top_10_directors)
"""

# pip install matplotlib :
"""
1. use  graphs , visualization

function  : 
1. plot 2. plt,bar(), plt.hist() 
2. plt.title()  ==> title  
3. plt.xlable()  ==> xlabel
4. plt.ylabel()  ==> ylabel
5. plt.show()

""" 

import matplotlib.pyplot as plt 

# line plot : 

"""
days = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15] 
temperature = [36,37,37.9 ,40,41,42.8,43.5,44.2,44.9,45.6,46.3,47.6,48.2,48.9,49.5]

plt.plot(days,temperature)
plt.title("gujarat temperature")
plt.xlabel("days")
plt.ylabel("temperature")
plt.show()
"""
# axis : 
"""
days = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25] 
temperature = [36,37,37.9 ,40,41,42.8,43.5,44.2,44.9,45.6,46.3,47.6,48.2,48.9,49.5,23,25,31.5,45,20,26,30,33,36,17]
plt.plot(days,temperature)
plt.axis([0,30,0,50])
plt.title("gujarat temperature")
plt.xlabel("days")
plt.ylabel("temperature")
plt.show()
"""
# color , marker ,linewidth , linestyle, ms ==> size  of  marker : 

"""
days = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15] 
temperature = [36,37,37.9 ,40,41,42.8,43.5,44.2,44.9,45.6,46.3,47.6,48.2,48.9,49.5]

plt.plot(days,temperature,color="r",marker="*",linestyle=":",linewidth=2,ms=10)
plt.title("ahmedabad temperature")
plt.xlabel("days")
plt.ylabel("temperature")
plt.show()
"""

# fontsize ,legend,grid: 

"""
days = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15] 
temperature = [36,37,37.9 ,40,41,42.8,43.5,44.2,44.9,45.6,46.3,47.6,48.2,48.9,49.5]

plt.plot(days,temperature,color="g",marker="*",linestyle=":",linewidth=2,ms=10)
plt.title("ahmedabad temperature",fontsize=15)
plt.xlabel("days",fontsize=18)
plt.ylabel("temperature",fontsize =18)
plt.legend("temp_line",fontsize=15,loc=1)  # by default loc =0  means left side 
plt.grid()
plt.show()
"""

# short cut  of  : color , marker , linestyle : 

days = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15] 
temperature = [36,37,37.9 ,40,41,42.8,43.5,44.2,44.9,45.6,46.3,47.6,48.2,48.9,49.5]

plt.plot(days,temperature,"rx:",linewidth=2,ms=10)   # g color  , marker : x linestyle : 
plt.title("ahmedabad temperature",fontsize=15)
plt.xlabel("days",fontsize=18)
plt.ylabel("temperature",fontsize =18)
plt.legend("temp_line",fontsize=15,loc=1)  # by default loc =0  means left side 
plt.grid()
plt.show()
