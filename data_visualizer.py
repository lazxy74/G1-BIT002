# data_visualizer.py
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

class DataPlotter(object):

    def __init__(self, data):
        self.data = data
        self.output_directory = "./books/"

    def plot_histogram(self):
        """
        基礎内容，要求：
        1，價格-數量關係圖；
        2，評分-數量關係圖；
        3，將這兩個圖畫在一個窗口中，左右分佈；
        4，算出價格中值和評分中值，分別在圖中畫出來，并以圖例説明；
        5，將結果圖以png格式保存在books文件路徑下。
        """
        df = pd.DataFrame(self.data)
        plt.figure(figsize=(12, 6))

        plt.subplot(1, 2, 1)
        plt.hist(df['Price'], bins=10, color='blue', alpha=0.85, edgecolor='black')
        plt.title('Book Price Distribution', fontsize=16, fontweight='bold')
        plt.xlabel('Price (£)', fontsize=12)
        plt.ylabel('Number of Books', fontsize=12)
        plt.axvline(x=np.nanmean(df['Price']), color='r', linestyle='--', linewidth=1.5, label='Mean Price')
        plt.legend(loc='upper right')
        plt.grid(axis='y')

        plt.subplot(1, 2, 2)
        plt.hist(df['Rating'], bins=5, color='pink', alpha=0.85, edgecolor='black')
        plt.title('Book Rating Distribution', fontsize=16, fontweight='bold')
        plt.xlabel('Rating', fontsize=12)
        plt.ylabel('Number of Books', fontsize=12)
        plt.axvline(x=np.nanmean(df['Rating']), color='r', linestyle='--', linewidth=1.5, label='Mean Rating')
        plt.legend(loc='upper right')
        plt.grid(axis='y')

        plt.tight_layout()
        plt.savefig(self.output_directory + 'figure 1.png')
        plt.show()

    def analyze_relationship(self):
        """
        進階内容，要求：
        1，計算出圖書介紹的單字數量;
        2，畫出價格-單字數量關係圖;
        3，畫出評分-單字數量關係圖;
        4，將兩個圖畫在同一個窗口中，左右分佈；
        5，將結果圖以png格式保存在books文件路徑下。
        """
        df = pd.DataFrame(self.data)
        df['Description'] = df['Description'].apply(lambda x: x.replace('&nbsp;', ' ') if isinstance(x, str) else x)
        df['WordCount'] = df['Description'].apply(lambda x: len(x.split()))
        plt.figure(figsize=(12, 6))

        plt.subplot(1, 2, 1)
        plt.scatter(df['WordCount'], df['Price'], color='blue')
        plt.title('Book Price vs Word Count', fontsize=16, fontweight='bold')
        plt.xlabel('Word Count', fontsize=12)
        plt.ylabel('Price (£)', fontsize=12)
        plt.grid(True)

        plt.subplot(1, 2, 2)
        plt.scatter(df['WordCount'], df['Rating'], color='green')
        plt.title('Book Rating vs Word Count', fontsize=16, fontweight='bold')
        plt.xlabel('Word Count', fontsize=12)
        plt.ylabel('Rating', fontsize=12)
        plt.grid(True)

        plt.tight_layout()
        plt.savefig(self.output_directory + 'figure 2.png')
        plt.show()


# """
# 可用下面的程序測試你的程序，運行整體程序時要注釋掉
# """
# if __name__ == "__main__":
#     data = {
#         "Description": [
#             "Book One", "Book Two", "A Great Book", "Another Book Title",
#             "Interesting Read", "Book Title", "Short", "A Very Long Book Title",
#             "Medium Title", "A Book", "A Really Long Book Title That Goes On", "Title"
#         ],
#         "Price": [10, 15, 20, 25, 30, 15, 20, 25, 30, 35, 40, 15],
#         "Rating": [3, 4, 5, 4, 3, 4, 5, 2, 1, 3, 4, 5]
#     }
#     plotter = DataPlotter(data)
#     plotter.plot_histogram()
#     plotter.analyze_relationship()
