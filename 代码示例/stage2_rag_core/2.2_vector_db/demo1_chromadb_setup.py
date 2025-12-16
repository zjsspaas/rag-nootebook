"""
Demo 1: ChromaDB部署示例
功能：演示如何使用ChromaDB存储和检索向量
"""

import chromadb
from chromadb.config import Settings
from sentence_transformers import SentenceTransformer
import numpy as np
import uuid

class ChromaDBVectorStore:
    """ChromaDB向量存储类"""
    
    def __init__(self, collection_name: str = "documents", persist_directory: str = "./chroma_db"):
        """
        初始化ChromaDB
        
        Args:
            collection_name: 集合名称
            persist_directory: 持久化目录
        """
        # 初始化ChromaDB客户端
        self.client = chromadb.Client(Settings(
            chroma_db_impl="duckdb+parquet",
            persist_directory=persist_directory
        ))
        
        # 获取或创建集合
        try:
            self.collection = self.client.get_collection(name=collection_name)
            print(f"使用现有集合: {collection_name}")
        except:
            self.collection = self.client.create_collection(name=collection_name)
            print(f"创建新集合: {collection_name}")
        
        # 初始化Embedding模型
        print("加载Embedding模型...")
        self.embedding_model = SentenceTransformer('sentence-transformers/all-MiniLM-L6-v2')
        print("模型加载完成！")
    
    def add_documents(self, texts: list, metadatas: list = None):
        """
        添加文档到向量数据库
        
        Args:
            texts: 文本列表
            metadatas: 元数据列表（可选）
        """
        # 生成向量
        embeddings = self.embedding_model.encode(texts).tolist()
        
        # 生成ID
        ids = [str(uuid.uuid4()) for _ in texts]
        
        # 准备元数据
        if metadatas is None:
            metadatas = [{}] * len(texts)
        
        # 添加到集合
        self.collection.add(
            embeddings=embeddings,
            documents=texts,
            metadatas=metadatas,
            ids=ids
        )
        
        print(f"成功添加 {len(texts)} 个文档")
    
    def search(self, query: str, n_results: int = 5):
        """
        搜索相似文档
        
        Args:
            query: 查询文本
            n_results: 返回结果数量
        
        Returns:
            搜索结果
        """
        # 生成查询向量
        query_embedding = self.embedding_model.encode([query]).tolist()
        
        # 搜索
        results = self.collection.query(
            query_embeddings=query_embedding,
            n_results=n_results
        )
        
        return results
    
    def get_collection_info(self):
        """获取集合信息"""
        count = self.collection.count()
        print(f"集合中的文档数量: {count}")
        return count

def main():
    """主函数"""
    print("=" * 60)
    print("ChromaDB向量数据库示例")
    print("=" * 60)
    
    # 1. 初始化ChromaDB
    print("\n步骤1: 初始化ChromaDB")
    print("-" * 60)
    
    vector_store = ChromaDBVectorStore(collection_name="test_documents")
    
    # 2. 准备数据
    print("\n步骤2: 准备文档数据")
    print("-" * 60)
    
    documents = [
        "机器学习是AI的一个子领域，使计算机能够从数据中学习",
        "深度学习使用多层神经网络来模拟人脑的工作方式",
        "自然语言处理是AI的一个分支，专注于理解和生成人类语言",
        "计算机视觉是AI的一个领域，致力于使机器能够识别和理解视觉信息"
    ]
    
    metadatas = [
        {"source": "doc1", "topic": "机器学习"},
        {"source": "doc2", "topic": "深度学习"},
        {"source": "doc3", "topic": "自然语言处理"},
        {"source": "doc4", "topic": "计算机视觉"}
    ]
    
    print(f"准备添加 {len(documents)} 个文档")
    
    # 3. 添加文档
    print("\n步骤3: 添加文档到向量数据库")
    print("-" * 60)
    
    vector_store.add_documents(documents, metadatas)
    
    # 4. 查看集合信息
    print("\n步骤4: 查看集合信息")
    print("-" * 60)
    
    vector_store.get_collection_info()
    
    # 5. 搜索测试
    print("\n步骤5: 搜索测试")
    print("-" * 60)
    
    queries = [
        "什么是机器学习？",
        "AI如何理解语言？",
        "神经网络的应用"
    ]
    
    for query in queries:
        print(f"\n查询: {query}")
        results = vector_store.search(query, n_results=2)
        
        print("检索结果:")
        for i, (doc, metadata) in enumerate(zip(results['documents'][0], results['metadatas'][0]), 1):
            print(f"  {i}. {doc[:50]}...")
            print(f"     来源: {metadata.get('source', 'N/A')}, 主题: {metadata.get('topic', 'N/A')}")
    
    print("\n" + "=" * 60)
    print("演示完成！")
    print("=" * 60)
    print("\n提示：")
    print("- ChromaDB会自动持久化数据到磁盘")
    print("- 可以添加元数据进行过滤查询")
    print("- 适合中小规模的数据（<100万向量）")

if __name__ == "__main__":
    main()
