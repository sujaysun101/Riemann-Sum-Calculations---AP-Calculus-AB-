"""Riemann sum approximations. Pure standard library."""
def riemann(f,a,b,n,method="midpoint"):
    if n<=0: raise ValueError("n must be positive")
    if b<=a: raise ValueError("b must be greater than a")
    h=(b-a)/n
    if method=="left": return h*sum(f(a+i*h) for i in range(n))
    if method=="right": return h*sum(f(a+(i+1)*h) for i in range(n))
    if method=="midpoint": return h*sum(f(a+(i+0.5)*h) for i in range(n))
    if method=="trapezoid": return h*(0.5*f(a)+sum(f(a+i*h) for i in range(1,n))+0.5*f(b))
    if method=="simpson":
        if n%2: raise ValueError("Simpson's rule needs an even n")
        return (f(a)+f(b)+sum((4 if i%2 else 2)*f(a+i*h) for i in range(1,n)))*h/3
    raise ValueError("unknown method: %s"%method)
if __name__=="__main__":
    for m in ("left","right","midpoint","trapezoid","simpson"):
        print(m,riemann(lambda x:x*x,0.0,1.0,100,m))
