TOOLS = [
    {
        "name": "data_cleaning",
        "description": "清洗电商商品或订单数据，修复格式、去重、标准化分类。适合数据混乱、格式不统一时使用。",
        "input_schema": {
            "type": "object",
            "properties": {
                "data": {"type": "array", "items": {"type": "object"}, "description": "待清洗的数据列表"},
                "data_type": {"type": "string", "enum": ["products", "orders", "customers"], "description": "数据类型"}
            },
            "required": ["data"]
        }
    },
    {
        "name": "customer_service",
        "description": "回答客户关于退换货政策、物流时效、促销规则的问题，或查询客户订单状态。",
        "input_schema": {
            "type": "object",
            "properties": {
                "message": {"type": "string", "description": "客户的问题"},
                "customer_id": {"type": "string", "description": "客户ID，默认为1"}
            },
            "required": ["message"]
        }
    },
    {
        "name": "media_library_search",
        "description": "在商品素材库中语义搜索商品图片，返回匹配素材（图片URL+标签+描述+相似度分数）。",
        "input_schema": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "搜索关键词"},
                "limit": {"type": "integer", "description": "返回结果数量，默认3"}
            },
            "required": ["query"]
        }
    },
    {
        "name": "social_media",
        "description": "为电商商品生成小红书/抖音/微信公众号营销文案，包含标题、正文和话题标签。",
        "input_schema": {
            "type": "object",
            "properties": {
                "product_name": {"type": "string", "description": "商品名称"},
                "platform": {"type": "string", "enum": ["xiaohongshu", "douyin", "wechat"], "description": "目标平台"},
                "tone": {"type": "string", "enum": ["种草", "专业", "活泼"], "description": "内容基调"},
                "key_features": {"type": "array", "items": {"type": "string"}, "description": "商品核心特点"}
            },
            "required": ["product_name"]
        }
    },
    {
        "name": "live_clip",
        "description": "分析直播视频，识别精彩片段，用FFmpeg切片。适合直播录像自动后期处理。",
        "input_schema": {
            "type": "object",
            "properties": {
                "video_url": {"type": "string", "description": "视频文件URL"},
                "max_clips": {"type": "integer", "description": "最大切片数，默认3"},
                "clip_duration": {"type": "integer", "description": "每段时长秒数，默认30"}
            },
            "required": ["video_url"]
        }
    },
    {
        "name": "sales_training",
        "description": "启动AI陪练销售对话，AI扮演指定类型的客户，进行角色扮演练习。",
        "input_schema": {
            "type": "object",
            "properties": {
                "product_name": {"type": "string", "description": "训练用的商品名称"},
                "scenario": {"type": "string", "enum": ["product_intro", "objection_handling", "closing"], "description": "训练场景"},
                "customer_type": {"type": "string", "enum": ["skeptical", "hesitant", "price_sensitive"], "description": "客户类型"}
            },
            "required": ["product_name"]
        }
    },
]
