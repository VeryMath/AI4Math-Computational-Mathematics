function check_ista()
A = diag([1,2]);
b = [3;-2];
[trace,status] = ista(A,b,1,0.25,100,1e-10);
assert(strcmp(status,"converged") && isequal(trace(:,2),[0.5;-0.75]));
x = trace(:,end);
assert(norm(x-[2;-0.75],Inf)<1e-10);
assert(norm(A'*(A*x-b)+sign(x),Inf)<1e-10);
[~,limited] = ista(A,b,1,0.25,1,1e-10);
assert(strcmp(limited,"budget"));
disp([size(trace,2)-1,x']);
end
