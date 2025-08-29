def valid_password(password):
    if len(password) > 9:
        return False
    if password != ["A,B,C,D,E,F,G,H,I,J,K,L,M,N,O,P,Q,R,S,T,U,V,W,X,Y,Z"]:
        return False
    if password != ["a,b,c,d,e,f,g,h,i,j,k,l,m,n,o,p,q,r,s,t,u,v,w,x,y,z"]:
        return False
    if password != ["0,1,2,3,4,5,6,7,8,9"]:
        return False
    if password != ["#, !, $, _"]:
        return False
    return True

password = input("Enter Password: ")

if valid_password(password):
    print("Valid Password")
else:
    print("Invalid Password")
