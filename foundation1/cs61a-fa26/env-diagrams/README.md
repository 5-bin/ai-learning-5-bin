# 环境图练习

对应 CS61A Fall 2026 的 Lecture 4–6 与教材 1.6，共五张图，画的都是代码执行完时的状态。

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

## 4. Lab 2 Q6：同名函数与形参

```python
n = 7

def f(x):
    n = 8
    return x + 1

def g(x):
    n = 9
    def h():
        return x + 1
    return h

def f(f, x):
    return f(x + n)

f = f(g, n)
g = (lambda y: y())(f)
```

![Lab 2 Q6 的环境图](04-lab02-q6.svg)

- 第二个 `def f` 覆盖了第一个，所以 `n = 8` 从未执行。
- f1 中的 `f` 是形参，指向 `g`；`n` 沿父帧在 Global 找到 7，因此传给 `g` 的是 14。
- f4 由 f3 调用，但 `h` 定义在 f2，所以父帧是 f2，`x` 取 14，返回 15。

## 5. HW 2 Q3：make_repeater

```python
def increment(x):
    return x + 1
def make_repeater(f, n):
    def repeater(x):
        k = 0
        while k < n:
            x = f(x)
            k += 1
        return x
    return repeater
add_two = make_repeater(increment, 2)
r = add_two(5)
```

![make_repeater 的环境图](05-make-repeater.svg)

- `add_two` 指向 `repeater`，所以 f2 的标题是 `repeater`，父帧是 f1，`f` 和 `n` 都在 f1 中找到。
- f2 中 `x` 依次为 5、6、7，`k` 依次为 0、1、2，图中只画最后的值。
- f3、f4 由 f2 调用，但 `increment` 定义在全局，所以父帧是 Global。
