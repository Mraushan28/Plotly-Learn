

import plotly.graph_objects as go

x =[1,2,3,4]
y =[1,5,13,10]

fig = go.Figure(go.Scatter(x=x,y=y,mode="markers",marker_size = [40,50,10,50],text=["A","b","c"]))
fig.show()
