import math
import json
import argparse

def lengths(points):
    return [math.dist(a,b) for a,b in zip(points,points[1:])]
def route_length(points):
    return sum(lengths(points))
def sample(points,distance):
    if not points or not math.isfinite(distance):
        raise ValueError("Route and finite distance required")
    distance=max(0,min(distance,route_length(points)))
    for a,b,n in zip(points,points[1:],lengths(points)):
        if n and distance<=n:
            return [x+(y-x)*distance/n for x,y in zip(a,b)]
        distance-=n
    return list(points[-1])
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("points",help="JSON list of coordinates");p.add_argument("--distance",type=float,default=0);a=p.parse_args();points=json.loads(a.points);print(json.dumps({"length":route_length(points),"position":sample(points,a.distance)}))
