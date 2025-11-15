


import plotly.graph_objects as go

x1,y1 = [1,2,3,4,5],[5,4,6,7,3]
x2,y2 = [1,2,3,4,5],[15,41,26,7,13]
x3,y3 = [1,2,3,4,5],[12,14,9,7,15]

fig = go.Figure()

fig.add_trace(go.Scatter(x=x1,y=y1,name="Line 1",mode="lines"))
fig.add_trace(go.Scatter(x=x2,y=y2,name="line 2",mode="markers"))
fig.add_trace(go.Scatter(x=x3,y=y3,name="line 3",mode="lines+ markers"))

fig.show()