class TreeNode:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

def preorder(root):
    if root:
        print(root.data, end=" ")
        preorder(root.left)
        preorder(root.right)

def inorder(root):
    if root:
        inorder(root.left)
        print(root.data, end=" ")
        inorder(root.right)

def postorder(root):
    if root:
        postorder(root.left)
        postorder(root.right)
        print(root.data, end=" ")



def count_all_nodes(root):
    if root is None:
        return 0
    return 1 + count_all_nodes(root.left) + count_all_nodes(root.right)


def count_leaves(root):
    if root is None:
        return 0
    if root.left is None and root.right is None:
        return 1
    return count_leaves(root.left) + count_leaves(root.right)


def count_degree_one(root):
    if root is None:
        return 0
    is_degree_one = (root.left is not None) ^ (root.right is not None)
    count = 1 if is_degree_one else 0
    return count + count_degree_one(root.left) + count_degree_one(root.right)


def count_degree_two(root):
    if root is None:
        return 0
    count = 1 if (root.left and root.right) else 0
    return count + count_degree_two(root.left) + count_degree_two(root.right)



def sum_tree_data(root):
    if root is None:
        return 0
    return root.data + sum_tree_data(root.left) + sum_tree_data(root.right)


def search_target(root, target):
    if root is None:
        return False
    if root.data == target:
        return True
    return search_target(root.left, target) or search_target(root.right, target)


def build_tree(preorder, inorder):
    if not inorder or not preorder:
        return None
    root_val = preorder.pop(0)
    root = TreeNode(root_val)
    mid = inorder.index(root_val)

    root.left = build_tree(preorder, inorder[:mid])
    root.right = build_tree(preorder, inorder[mid + 1:])
    return root


def invert_tree(root):
    if root is None:
        return None
    # جابجایی فرزندان
    root.left, root.right = root.right, root.left
    # ادامه بازگشتی برای سطوح پایین‌تر
    invert_tree(root.left)
    invert_tree(root.right)
    return root