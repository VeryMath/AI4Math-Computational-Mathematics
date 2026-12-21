function [trace,status] = ista(A,b,lambda,h,budget,tol)
validateattributes(A,{'double'},{'2d','real','finite','nonempty'});
validateattributes(b,{'double'},{'column','real','finite'});
validateattributes(lambda,{'double'},{'scalar','real','finite','nonnegative'});
validateattributes(h,{'double'},{'scalar','real','finite','positive'});
validateattributes(budget,{'double'},{'scalar','finite','integer','positive'});
validateattributes(tol,{'double'},{'scalar','real','finite','nonnegative'});
assert(size(A,1)==numel(b) && h*norm(A,2)^2<=1);
trace = zeros(size(A,2),budget+1);
status = "budget";
for k=1:budget
    x = trace(:,k);
    v = x - h*(A'*(A*x-b));
    trace(:,k+1) = sign(v).*max(abs(v)-h*lambda,0);
    if norm(trace(:,k+1)-x,Inf)/h <= tol
        trace = trace(:,1:k+1);
        status = "converged";
        return
    end
end
end
