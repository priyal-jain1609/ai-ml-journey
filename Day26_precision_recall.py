# - Precision = model ne jitno ko 1 bola, unme se sach me kitne 1 the.
# - Recall = sach me 1 walo me se model ne kitne pakde.
# - Confusion matrix chaaro type ki galti dikhata hai.
# - Churn me recall important hai.

from sklearn.metrics import accuracy_score, precision_score, recall_score, confusion_matrix

actual    = [1, 1, 1, 1, 1, 0, 0, 0, 0, 0]
predicted = [1, 1, 1, 0, 0, 1, 0, 0, 0, 0]

print("Accuracy:", accuracy_score(actual, predicted))
print("Precision:", precision_score(actual, predicted))
print("Recall:", recall_score(actual, predicted))
print("Confusion matrix:")
print(confusion_matrix(actual, predicted))