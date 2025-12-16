# RAG课程代码示例

## 📁 目录结构

```
代码示例/
├── README.md (本文件)
├── requirements.txt (全局依赖)
├── stage1_basics/ (阶段1: 基础理论与环境准备)
│   ├── 1.1_principle/
│   │   ├── demo1_huggingface_api.py
│   │   └── requirements.txt
│   └── 1.2_data_preparation/
│       ├── demo1_data_cleaning.py
│       ├── demo2_format_conversion.py
│       └── sample_data/
├── stage2_rag_core/ (阶段2: RAG核心技术实战)
│   ├── 2.1_chunking_embedding/
│   │   ├── demo1_text_chunking.py
│   │   ├── demo2_embedding.py
│   │   └── requirements.txt
│   ├── 2.2_vector_db/
│   │   ├── demo1_chromadb_setup.py
│   │   ├── demo2_milvus_setup.py
│   │   └── requirements.txt
│   └── 2.3_retrieval/
│       ├── demo1_hybrid_retrieval.py
│       └── requirements.txt
├── stage3_integration/ (阶段3: 系统集成与优化)
│   ├── 3.1_llm_integration/
│   │   ├── demo1_langchain_rag.py
│   │   ├── demo2_prompt_engineering.py
│   │   └── requirements.txt
│   └── 3.2_evaluation/
│       ├── demo1_evaluation_metrics.py
│       └── requirements.txt
└── stage4_deployment/ (阶段4: 部署与展示)
    ├── 4.1_containerization/
    │   ├── Dockerfile
    │   ├── docker-compose.yml
    │   ├── app.py
    │   └── requirements.txt
    └── 4.2_final_project/
        ├── complete_rag_system.py
        └── requirements.txt
```

## 🚀 快速开始

### 环境要求

- Python 3.8+
- pip

### 安装依赖

```bash
# 安装全局依赖
pip install -r requirements.txt

# 或安装特定阶段的依赖
cd stage1_basics/1.1_principle
pip install -r requirements.txt
```

### 运行示例

```bash
# 进入对应的目录
cd stage1_basics/1.1_principle

# 运行示例代码
python demo1_huggingface_api.py
```

## 📚 各阶段代码说明

### 阶段1: 基础理论与环境准备

**1.1 原理导论**
- `demo1_huggingface_api.py`: Hugging Face模型API调用示例

**1.2 数据准备**
- `demo1_data_cleaning.py`: 数据清洗示例
- `demo2_format_conversion.py`: 格式转换示例

### 阶段2: RAG核心技术实战

**2.1 文档切分与向量化**
- `demo1_text_chunking.py`: 文档切分示例
- `demo2_embedding.py`: 向量化示例

**2.2 向量数据库部署**
- `demo1_chromadb_setup.py`: ChromaDB部署示例
- `demo2_milvus_setup.py`: Milvus部署示例

**2.3 检索优化**
- `demo1_hybrid_retrieval.py`: 混合检索示例

### 阶段3: 系统集成与优化

**3.1 LLM集成与提示工程**
- `demo1_langchain_rag.py`: LangChain RAG完整示例
- `demo2_prompt_engineering.py`: 提示工程示例

**3.2 系统评估**
- `demo1_evaluation_metrics.py`: 评估指标示例

### 阶段4: 部署与展示

**4.1 容器化部署**
- `app.py`: Streamlit Web应用
- `Dockerfile`: Docker镜像定义
- `docker-compose.yml`: Docker Compose配置

**4.2 最终项目**
- `complete_rag_system.py`: 完整RAG系统示例

## ⚠️ 注意事项

1. **模型下载**：首次运行需要下载模型，可能需要一些时间
2. **资源要求**：某些示例需要GPU支持，请检查环境
3. **数据准备**：部分示例需要准备数据文件，请查看对应的README
4. **依赖冲突**：如果遇到依赖冲突，建议使用虚拟环境

## 🐛 常见问题

**Q: 模型下载很慢怎么办？**
A: 可以使用镜像源或手动下载模型到本地。

**Q: 内存不足怎么办？**
A: 使用更小的模型或启用CPU模式（速度较慢）。

**Q: 如何选择GPU/CPU？**
A: 代码中会自动检测，也可以手动指定device参数。

## 📖 更多信息

- 详细说明请参考各阶段的README文件
- 教学手册请参考 `../教学手册/` 目录
- 如有问题，请查看对应模块的文档

## 📝 许可证

本代码示例仅用于教学目的。
