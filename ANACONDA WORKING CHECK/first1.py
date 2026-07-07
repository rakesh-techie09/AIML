print("===== AI & ML Environment Check =====\n")

# 1. Check NumPy
try:
    import numpy as np
    arr = np.array([10, 20, 30])
    print("✅ NumPy is working")
    print("Array:", arr)
except Exception as e:
    print("❌ NumPy Error:", e)

print()

# 2. Check Pandas
try:
    import pandas as pd
    df = pd.DataFrame({
        "Name": ["Alice", "Bob"],
        "Marks": [85, 90]
    })
    print("✅ Pandas is working")
    print(df)
except Exception as e:
    print("❌ Pandas Error:", e)

print()

# 3. Check Matplotlib
try:
    import matplotlib.pyplot as plt

    plt.plot([1, 2, 3], [2, 4, 6])
    plt.title("Matplotlib Test")
    plt.xlabel("X")
    plt.ylabel("Y")
    plt.show()

    print("✅ Matplotlib is working")
except Exception as e:
    print("❌ Matplotlib Error:", e)

print()

# 4. Check Scikit-learn
try:
    from sklearn.datasets import load_iris

    iris = load_iris()
    print("✅ Scikit-learn is working")
    print("Dataset Name:", iris["DESCR"].split("\n")[0])
    print("Number of Samples:", len(iris.data))
    print("Number of Features:", len(iris.feature_names))
except Exception as e:
    print("❌ Scikit-learn Error:", e)

print("\n===== Check Completed =====")