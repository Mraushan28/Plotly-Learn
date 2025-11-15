 # Plotly ek Python visualization library hai jisse tu interactive charts aur dashboards bana sakta hai —
 # jaise:

 # Zoom karne wale graphs 

# Hover tooltip (data dikhata hai jab mouse le jao)

 # Real-time updates

 # 3D plots

"""

import plotly.express as px

x=[1,2,3,5,8,9,7,4]
y=[11,12,0,5,2,7,1,3]

fig = px.line(x=x,y=y,title="line Graph")

fig.show()

"""

import plotly.graph_objects as go

x=[1,2,3,5,8,9,7,4]
y=[11,12,0,5,2,7,1,3]


fig = go.Figure(go.Scatter(x = x,y = y))
fig.update_layout(title="Line Graph",xaxis_title="this is x",yaxis_title="this is y")





fig.show()

