# 环境图练习

对应 CS61A Fall 2026 的 Lecture 4–6 与教材 1.6，共三张图，画的都是代码执行完时的状态。

图例：灰框是全局帧，紫框是调用产生的局部帧，绿框是函数值。实线表示名字绑定到哪个函数，左侧虚线指向父帧。

## 1. 局部名字

```python
x = 2
def g(y):
    x = 2 * y
    return x + 1
r = g(x)
```

![局部名字的环境图](01-local-name.svg)

函数体内的赋值只在 f1 中新建绑定，全局的 `x` 仍是 2。

## 2. 返回函数

```python
def make_adder(n):
    def adder(k):
        return k + n
    return adder
add_three = make_adder(3)
r = add_three(4)
```

![make_adder 的环境图](02-make-adder.svg)

`adder` 定义在 f1 中，所以它的父帧是 f1。f2 里没有 `n`，沿父帧到 f1 找到 3，这就是闭包。

## 3. 函数作参数与 lambda

```python
def twice(f):
    return lambda x: f(f(x))
square = lambda y: y * y
r = twice(square)(3)
```

![twice 与 lambda 的环境图](03-twice-lambda.svg)

f3、f4 在 f2 执行时被调用，但 `λ(y)` 定义在全局，所以父帧是 Global。父帧由定义位置决定，与调用位置无关。
