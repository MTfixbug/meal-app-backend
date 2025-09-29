"""
Meal Database Module

This module contains all meal data for the random meal suggestion API.
Data is stored as Python lists of dictionaries to avoid external dependencies.

Each dish dictionary contains:
- ten_mon: Name of the dish (in Vietnamese)
- nguyen_lieu: List of ingredients
- cach_lam: List of cooking steps
"""

from typing import List, Dict, Any

# Main meat/fish dishes (món mặn chính) - focusing on fish and frog dishes as requested
MON_MAN_CHINH: List[Dict[str, Any]] = [
    {
        "ten_mon": "Cá rô phi sốt cà chua",
        "nguyen_lieu": ["Cá rô phi", "Cà chua", "Hành tây", "Tỏi", "Gừng", "Nước mắm", "Đường", "Dầu ăn"],
        "cach_lam": [
            "Rửa sạch cá, ướp với muối và tiêu 15 phút",
            "Cắt cà chua múi cau, hành tây thái lát",
            "Chiên cá vàng hai mặt, vớt ra",
            "Phi thơm tỏi gừng, cho hành tây và cà chua vào xào",
            "Thêm nước mắm, đường, cho cá vào đun 10 phút"
        ]
    },
    {
        "ten_mon": "Ếch xào lăn",
        "nguyen_lieu": ["Ếch", "Sả", "Tỏi", "Ớt", "Lá chanh", "Nước mắm", "Đường", "Dầu ăn"],
        "cach_lam": [
            "Sơ chế ếch, chặt miếng vừa ăn",
            "Ướp ếch với nước mắm, tiêu 30 phút",
            "Phi thơm tỏi ớt sả",
            "Cho ếch vào xào săn lại",
            "Nêm gia vị, thêm lá chanh, xào đến chín"
        ]
    },
    {
        "ten_mon": "Cá kho tộ",
        "nguyen_lieu": ["Cá thu", "Thịt ba chỉ", "Nước dừa", "Nước mắm", "Đường thốt nốt", "Tỏi", "Ớt"],
        "cach_lam": [
            "Thái cá miếng dày, ướp gia vị",
            "Thái thịt ba chỉ miếng nhỏ",
            "Làm nước màu với đường thốt nốt",
            "Xếp cá và thịt vào niêu, đổ nước dừa",
            "Kho nhỏ lửa 45 phút đến sệt nước"
        ]
    },
    {
        "ten_mon": "Cá diêu hồng nướng giấy bạc",
        "nguyen_lieu": ["Cá diêu hồng", "Tỏi", "Sả", "Riềng", "Lá chuối", "Nước mắm", "Dầu điều"],
        "cach_lam": [
            "Rửa sạch cá, rạch dao nhẹ",
            "Làm hỗn hợp ướp từ tỏi, sả, riềng băm",
            "Ướp cá 2 tiếng",
            "Gói cá trong lá chuối và giấy bạc",
            "Nướng than 25 phút mỗi mặt"
        ]
    },
    {
        "ten_mon": "Ếch om chuối đậu",
        "nguyen_lieu": ["Ếch", "Chuối xanh", "Đậu cove", "Nước dừa", "Nước mắm", "Tỏi", "Sả"],
        "cach_lam": [
            "Sơ chế ếch, cắt miếng",
            "Gọt chuối, cắt khúc",
            "Phi thơm tỏi sả",
            "Cho ếch xào săn, thêm nước dừa",
            "Thêm chuối và đậu, om 20 phút"
        ]
    },
    {
        "ten_mon": "Cá chép om dưa",
        "nguyen_lieu": ["Cá chép", "Dưa chua", "Thịt ba chỉ", "Cà chua", "Nước mắm", "Tiêu", "Hành lá"],
        "cach_lam": [
            "Làm sạch cá, cắt khúc",
            "Thái thịt ba chỉ miếng mỏng",
            "Xào thịt cho ra mỡ",
            "Cho cá vào om với dưa chua",
            "Thêm cà chua, nêm nếm và om 30 phút"
        ]
    },
    {
        "ten_mon": "Cá tra nướng trui",
        "nguyen_lieu": ["Cá tra", "Tỏi", "Sả", "Ớt", "Riềng", "Nước mắm", "Mắm ruốc", "Lá chuối"],
        "cach_lam": [
            "Phi lê cá tra, cắt miếng vuông",
            "Làm gia vị nướng từ tỏi, sả, ớt",
            "Ướp cá 1 tiếng",
            "Gói cá trong lá chuối",
            "Nướng trên vỉ 15 phút"
        ]
    },
    {
        "ten_mon": "Ếch nướng lá chuối",
        "nguyen_lieu": ["Ếch", "Lá chuối", "Tỏi", "Sả", "Mắm tôm", "Ớt", "Lá lốt", "Dầu ăn"],
        "cach_lam": [
            "Làm sạch ếch, ướp gia vị",
            "Làm nhân từ tỏi, sả, mắm tôm",
            "Nhồi nhân vào bụng ếch",
            "Gói ếch bằng lá lốt và lá chuối",
            "Nướng than hồng 30 phút"
        ]
    },
    {
        "ten_mon": "Cá lóc nướng muối ớt",
        "nguyen_lieu": ["Cá lóc", "Muối", "Tiêu", "Ớt", "Sả", "Tỏi", "Mỡ hành", "Lá chuối"],
        "cach_lam": [
            "Cắt cá lóc miếng dày",
            "Ướp muối tiêu ớt 30 phút",
            "Quết mỡ hành lên mặt cá",
            "Gói lá chuối",
            "Nướng than 20 phút mỗi mặt"
        ]
    },
    {
        "ten_mon": "Cá rô đồng om măng chua",
        "nguyen_lieu": ["Cá rô đồng", "Măng chua", "Thịt ba chỉ", "Nước dừa", "Nước mắm", "Ớt", "Hành lá"],
        "cach_lam": [
            "Rửa sạch cá, cắt khúc",
            "Thái thịt và măng chua",
            "Xào thịt cho thơm",
            "Cho cá và măng vào om",
            "Thêm nước dừa, om 25 phút"
        ]
    },
    {
        "ten_mon": "Ếch chiên giòn",
        "nguyen_lieu": ["Ëch", "Bột chiên giòn", "Trứng", "Tỏi", "Ớt", "Lá chanh", "Dầu ăn", "Muối tiêu"],
        "cach_lam": [
            "Sơ chế ếch, cắt miếng vừa ăn",
            "Ướp ếch với muối tiêu tỏi 30 phút",
            "Tẩm bột chiên giòn pha với trứng",
            "Chiên ếch trong dầu nóng đến vàng giòn",
            "Rắc lá chanh và ớt lên trên"
        ]
    },
    {
        "ten_mon": "Cá basa kho riềng",
        "nguyen_lieu": ["Cá basa", "Riềng", "Nước dừa", "Nước mắm", "Đường", "Ớt", "Hành tím"],
        "cach_lam": [
            "Cắt cá basa miếng vuông",
            "Ướp với nước mắm và tiêu",
            "Đắp riềng băm lên cá",
            "Kho với nước dừa và đường",
            "Kho đến sệt nước và thơm"
        ]
    },
    {
        "ten_mon": "Cá đuối nướng me",
        "nguyen_lieu": ["Cá đuối", "Me", "Tỏi", "Ớt", "Nước mắm", "Đường", "Lá chuối", "Hành lá"],
        "cach_lam": [
            "Rửa sạch cá đuối",
            "Làm nước sốt me chua ngọt",
            "Ướp cá với nước sốt 1 tiếng",
            "Gói lá chuối nướng 20 phút",
            "Phủ nước sốt me lên trước khi ăn"
        ]
    },
    {
        "ten_mon": "Ếch xào sa tế",
        "nguyen_lieu": ["Ếch", "Sa tế", "Sả", "Tỏi", "Hành tây", "Ớt chuông", "Nước mắm", "Đường"],
        "cach_lam": [
            "Sơ chế ëch, cắt miếng",
            "Ướp ếch với sa tế và nước mắm",
            "Phi thơm tỏi sả",
            "Xào ếch với hành tây và ớt chuông",
            "Nêm nếm vừa ăn"
        ]
    },
    {
        "ten_mon": "Cá linh om chuối xanh",
        "nguyen_lieu": ["Cá linh", "Chuối xanh", "Nước dừa", "Tỏi", "Sả", "Nước mắm", "Ớt", "Rau răm"],
        "cach_lam": [
            "Rửa sạch cá linh",
            "Cắt chuối xanh khúc nhỏ",
            "Phi thơm tỏi sả ớt",
            "Om cá với nước dừa",
            "Thêm chuối xanh om đến mềm"
        ]
    }
]

# Vegetable dishes to accompany meat dishes (món rau ăn kèm)
MON_MAN_RAU: List[Dict[str, Any]] = [
    {
        "ten_mon": "Canh chua cá",
        "nguyen_lieu": ["Đầu cá", "Me", "Thơm", "Cà chua", "Đậu bắp", "Giá đỗ", "Ngò gai", "Nước mắm"],
        "cach_lam": [
            "Nấu nước dùng từ đầu cá",
            "Thêm me, thơm, cà chua",
            "Cho đậu bắp và giá đỗ vào",
            "Nêm nếm chua ngọt vừa ăn",
            "Rắc ngò gai trước khi tắt bếp"
        ]
    },
    {
        "ten_mon": "Rau muống xào tỏi",
        "nguyen_lieu": ["Rau muống", "Tỏi", "Ớt", "Nước mắm", "Dầu ăn", "Tiêu"],
        "cach_lam": [
            "Nhặt rau muống, rửa sạch",
            "Chen tỏi ớt",
            "Đun dầu nóng phi thơm tỏi ớt",
            "Cho rau muống vào xào nhanh tay",
            "Nêm nước mắm và tiêu"
        ]
    },
    {
        "ten_mon": "Canh khổ qua nhồi thịt",
        "nguyen_lieu": ["Khổ qua", "Thịt heo xay", "Hành tím", "Nước mắm", "Tiêu", "Hành lá"],
        "cach_lam": [
            "Cắt khổ qua khúc, khoét ruột",
            "Trộn thịt xay với gia vị",
            "Nhồi thịt vào khổ qua",
            "Nấu canh với nước trong",
            "Nêm vừa ăn và cho hành lá"
        ]
    },
    {
        "ten_mon": "Súp măng cua",
        "nguyen_lieu": ["Măng tươi", "Cua đồng", "Trứng gà", "Nước dùng xương", "Bột năng", "Hành lá"],
        "cach_lam": [
            "Luộc cua lấy thịt",
            "Thái măng tươi sợi nhỏ",
            "Nấu măng với nước dùng",
            "Thêm thịt cua và trứng đánh tan",
            "Thêm bột năng để quánh"
        ]
    },
    {
        "ten_mon": "Canh bí đao nấu tôm",
        "nguyen_lieu": ["Bí đao", "Tôm khô", "Hành tím", "Nước mắm", "Tiêu", "Hành lá", "Rau răm"],
        "cach_lam": [
            "Ngâm tôm khô cho mềm",
            "Gọt bí đao cắt miếng",
            "Phi hành tím với tôm",
            "Nấu bí đao với nước",
            "Nêm gia vị và cho rau thơm"
        ]
    }
]

# Vegetarian dishes (món chay)
MON_CHAY: List[Dict[str, Any]] = [
    {
        "ten_mon": "Đậu hũ sốt cà chua",
        "nguyen_lieu": ["Đậu hũ", "Cà chua", "Hành tây", "Tỏi", "Nước tương", "Đường", "Dầu ăn"],
        "cach_lam": [
            "Cắt đậu hũ miếng vuông, chiên vàng",
            "Thái cà chua và hành tây",
            "Phi thơm tỏi",
            "Xào cà chua và hành tây",
            "Cho đậu hũ vào trộn đều"
        ]
    },
    {
        "ten_mon": "Cà ri chay",
        "nguyen_lieu": ["Cà ri bột", "Khoai tây", "Cà rót", "Đậu cove", "Nước dừa", "Sả", "Lá cà ri"],
        "cach_lam": [
            "Phi thơm sả và lá cà ri",
            "Pha cà ri với nước dừa",  
            "Thêm khoai tây và cà rót",
            "Cho đậu cove vào nấu",
            "Nấu đến khi rau mềm"
        ]
    },
    {
        "ten_mon": "Nấm xào cải thảo",
        "nguyen_lieu": ["Nấm tươi", "Cải thảo", "Tỏi", "Nước tương", "Dầu mè", "Tiêu", "Hành lá"],
        "cach_lam": [
            "Thái nấm lát mỏng",
            "Cắt cải thảo miếng vừa",
            "Phi thơm tỏi",
            "Xào nấm trước",
            "Thêm cải thảo xào cùng"
        ]
    },
    {
        "ten_mon": "Canh chua chay",
        "nguyen_lieu": ["Me", "Thơm", "Cà chua", "Đậu bắp", "Giá đỗ", "Nấm rơm", "Muối", "Đường"],
        "cach_lam": [
            "Nấu nước me chua",
            "Thêm thơm và cà chua",
            "Cho các loại rau vào",
            "Nêm muối đường vừa ăn",
            "Nấu đến rau chín tới"
        ]
    },
    {
        "ten_mon": "Miến gà chay",
        "nguyen_lieu": ["Miến dong", "Nấm hương", "Cà rót", "Tàu hũ ky", "Nước tương", "Dầu mè"],
        "cach_lam": [
            "Ngâm miến và nấm cho mềm",
            "Thái cà rót sợi nhỏ",
            "Xào nấm thơm",
            "Nấu miến với nước trong",
            "Thêm tàu hũ ky và gia vị"
        ]
    },
    {
        "ten_mon": "Bánh mì chay nướng",
        "nguyen_lieu": ["Bánh mì", "Pate chay", "Dưa leo", "Cà chua", "Rau sống", "Tương ớt", "Bơ thực vật"],
        "cach_lam": [
            "Cắt bánh mì dọc",
            "Nướng bánh cho giòn",
            "Phết pate chay",
            "Xếp rau sống vào",
            "Thêm tương ớt theo ý thích"
        ]
    },
    {
        "ten_mon": "Cơm âm phủ chay", 
        "nguyen_lieu": ["Gạo tẻ", "Đậu xanh", "Nước dừa", "Lá chuối", "Muối", "Đường", "Vừng rang"],
        "cach_lam": [
            "Nấu cơm với nước dừa",
            "Nấu đậu xanh nhuyễn",
            "Trộn cơm với đậu xanh",
            "Gói lá chuối và hấp",
            "Rắc vừng lên trên"
        ]
    }
]