"""
Demo 2: 向量化示例
功能：演示如何使用Sentence Transformers将文本转换为向量
"""

from sentence_transformers import SentenceTransformer
import numpy as np
from typing import List
import pickle
from sklearn.metrics.pairwise import cosine_similarity

class EmbeddingGenerator:
    """向量生成器"""
    
    def __init__(self, model_name: str = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"):
        """
        初始化Embedding生成器
        
        Args:
            model_name: 模型名称，可选：
                - "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2" (多语言，推荐)
                - "sentence-transformers/all-MiniLM-L6-v2" (英文，轻量级)
                - "shibing624/text2vec-base-chinese" (中文专用)
        """
        print(f"加载模型: {model_name}")
        print("首次运行需要下载模型，可能需要一些时间...")
        self.model = SentenceTransformer(model_name)
        print("模型加载完成！")
    
    def generate_embeddings(self, texts: List[str], batch_size: int = 32, show_progress: bool = True) -> np.ndarray:
        """
        生成文本向量
        
        Args:
            texts: 文本列表
            batch_size: 批处理大小
            show_progress: 是否显示进度条
        
        Returns:
            向量数组，shape: (n_texts, embedding_dim)
        """
        embeddings = self.model.encode(
            texts,
            show_progress_bar=show_progress,
            batch_size=batch_size,
            convert_to_numpy=True,
            normalize_embeddings=True  # 归一化，便于计算相似度
        )
        return embeddings
    
    def save_embeddings(self, embeddings: np.ndarray, filepath: str):
        """保存向量到文件"""
        with open(filepath, 'wb') as f:
            pickle.dump(embeddings, f)
        print(f"向量已保存到: {filepath}")
    
    def load_embeddings(self, filepath: str) -> np.ndarray:
        """从文件加载向量"""
        with open(filepath, 'rb') as f:
            embeddings = pickle.load(f)
        return embeddings
    
    def compute_similarity(self, embedding1: np.ndarray, embedding2: np.ndarray) -> float:
        """
        计算两个向量的余弦相似度
        
        Args:
            embedding1: 向量1
            embedding2: 向量2
        
        Returns:
            相似度分数 (0-1之间，越接近1越相似)
        """
        similarity = cosine_similarity([embedding1], [embedding2])[0][0]
        return float(similarity)

def main():
    """主函数"""
    print("=" * 60)
    print("文本向量化示例")
    print("=" * 60)
    
    # 1. 初始化
    print("\n步骤1: 初始化Embedding生成器")
    print("-" * 60)
    
    # 使用多语言模型（支持中英文）
    generator = EmbeddingGenerator()
    
    # 2. 准备文本
    print("\n步骤2: 准备文本数据")
    print("-" * 60)
    
    texts = [
        "人工智能是计算机科学的一个分支",
        "机器学习是AI的一个子领域",
        "今天天气真好"
    ]
    
    print(f"准备 {len(texts)} 个文本:")
    for i, text in enumerate(texts, 1):
        print(f"  {i}. {text}")
    
    # 3. 生成向量
    print("\n步骤3: 生成向量")
    print("-" * 60)
    
    embeddings = generator.generate_embeddings(texts)
    print(f"向量形状: {embeddings.shape}")
    print(f"向量维度: {embeddings.shape[1]}")
    
    # 4. 计算相似度
    print("\n步骤4: 计算文本相似度")
    print("-" * 60)
    
    print("\n文本相似度矩阵:")
    similarity_matrix = cosine_similarity(embeddings)
    
    for i in range(len(texts)):
        for j in range(i+1, len(texts)):
            similarity = similarity_matrix[i][j]
            print(f"  '{texts[i][:20]}...' vs '{texts[j][:20]}...': {similarity:.4f}")
    
    # 5. 查询示例
    print("\n步骤5: 查询相似文本")
    print("-" * 60)
    
    query = "什么是机器学习？"
    print(f"查询: {query}")
    
    query_embedding = generator.generate_embeddings([query])[0]
    
    # 计算查询与所有文本的相似度
    similarities = cosine_similarity([query_embedding], embeddings)[0]
    
    # 排序
    sorted_indices = np.argsort(similarities)[::-1]
    
    print("\n相似度排序:")
    for i, idx in enumerate(sorted_indices, 1):
        print(f"  {i}. {texts[idx]} (相似度: {similarities[idx]:.4f})")
    
    # 6. 保存和加载
    print("\n步骤6: 保存和加载向量")
    print("-" * 60)
    
    save_path = "embeddings.pkl"
    generator.save_embeddings(embeddings, save_path)
    
    loaded_embeddings = generator.load_embeddings(save_path)
    print(f"加载成功，形状: {loaded_embeddings.shape}")
    
    print("\n" + "=" * 60)
    print("演示完成！")
    print("=" * 60)
    print("\n提示：")
    print("- 可以根据语言选择不同的模型")
    print("- 向量归一化后，余弦相似度范围是0-1")
    print("- 批量处理可以提高效率")

if __name__ == "__main__":
    main()
