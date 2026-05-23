#BFS | AI_Project
import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
sys.stdin = io.TextIOWrapper(sys.stdin.buffer, encoding='utf-8')


# 1. تعريف الـ Graph باللغة العربية
graph = {
    "الشمالية": {"الخوارزمي": 30, "علوم الأرض": 25, "علوم": 10},
    "علوم الأرض": {"الشمالية": 25, "كلية الرياضة": 15, "الخوارزمي": 30, "علوم": 30},
    "علوم": {"الشمالية": 10, "علوم الأرض": 30, "الخوارزمي": 25, "مكتبة": 20},
    "الخوارزمي": {"الشمالية": 30, "علوم الأرض": 30, "علوم": 25, "كلية الرياضة": 20, "كيمياء": 20, "مكتبة": 10, "مقدسي": 25},
    "كلية الرياضة": {"الشمالية": 25, "علوم الأرض": 15, "الخوارزمي": 20},
    "مقدسي": {"الخوارزمي": 25, "مكتبة": 5},
    "مكتبة": {"الخوارزمي": 10, "علوم": 20, "مقدسي": 5, "كيمياء": 15, "الآثار": 27},
    "كيمياء": {"الخوارزمي": 20, "مكتبة": 15, "التربية": 10, "شرقية": 70},
    "الآثار": {"مكتبة": 27, "الرئاسة": 5, "غربية": 13, "لغات": 20},
    "غربية": {"الآثار": 13, "الرئاسة": 50},
    "الرئاسة": {"الآثار": 5, "غربية": 50, "التربية": 10, "الحجاوي": 35},
    "التربية": {"كيمياء": 10, "الرئاسة": 10, "شرقية": 40, "آداب": 15},
    "شرقية": {"كيمياء": 70, "التربية": 40, "فنون": 20},
    "لغات": {"الآثار": 20, "قانون": 13, "الحجاوي": 25},
    "قانون": {"لغات": 13, "الحجاوي": 33},
    "الحجاوي": {"الرئاسة": 35, "لغات": 25, "قانون": 33, "الجنوبية": 60},
    "فنون": {"شرقية": 20, "آداب": 7},
    "آداب": {"التربية": 15, "فنون": 7, "شريعة": 8, "الجنوبية": 75},
    "الجنوبية": {"الحجاوي": 60, "آداب": 75},
    "شريعة": {"آداب": 8, "اقتصاد": 150},
    "اقتصاد": {"شريعة": 150, "طب": 20},
    "طب": {"اقتصاد": 20}
}

# 2. دالة حساب التكلفة الإجمالية
def calculate_total_cost(path, graph):
    total_cost = 0
    for i in range(len(path) - 1):
        total_cost += graph[path[i]][path[i+1]]
    return total_cost

# 3. خوارزمية الـ BFS بدون استخدام أي مكتبة
def bfs(graph, start, goal):
    visited = set()
    
    # هنا قمنا بإنشاء List عادية بدل الـ deque
    queue = [[start]]
    
    if start == goal:
        return [start]
        
    while queue:
        # التعديل الهام هنا: استخدمنا pop(0) لسحب أول عنصر من اليسار في الـ List العادية
        path = queue.pop(0)
        node = path[-1]
        
        if node not in visited:
            visited.add(node)
            
            if node == goal:
                return path
            
            for neighbor in graph.get(node, {}):
                if neighbor not in visited:
                    new_path = list(path)
                    new_path.append(neighbor)
                    
                    # استخدام دالة append العادية للإضافة في نهاية القائمة
                    queue.append(new_path)
                    
    return None

# --- نظام الإدخال والطباعة ---
print("BFS")
print("المباني المتاحة في النظام:")
print(", ".join(graph.keys()))
print("-" * 50)

start_node = input("أدخل موقعك الحالي (البداية): ").strip()
goal_node = input("أدخل وجهتك (الهدف): ").strip()

print("-" * 50)

if start_node not in graph or goal_node not in graph:
    print("خطأ: أحد المباني المدخلة غير موجود. تأكد من صحة الحروف!")
else:
    result_path = bfs(graph, start_node, goal_node)

    if result_path:
        
        print(f"البداية: {start_node} -> الهدف: {goal_node}")
        print(f"المسار المستخرج: {' -> '.join(result_path)}")
        print(f"المسافة الإجمالية المستغرقة: {calculate_total_cost(result_path, graph)} متر")
    else:
        print("لم يتم العثور على مسار بين المواقع المحددة.")