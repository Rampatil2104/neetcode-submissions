/**
 * Definition for a binary tree node.
 * struct TreeNode {
 *     int val;
 *     TreeNode *left;
 *     TreeNode *right;
 *     TreeNode() : val(0), left(nullptr), right(nullptr) {}
 *     TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}
 *     TreeNode(int x, TreeNode *left, TreeNode *right) : val(x), left(left), right(right) {}
 * };
 */

class Solution {
private:
    int findDepth(TreeNode* root){
        if(!root) return 0;
        int l = 0;
        int r =0;
        if(root->left){
            l = 1+ findDepth(root->left);
        } 
        if(root->right){
            r =  1+findDepth(root->right);
        }
        return max(l,r);

    }
public:
    int maxDepth(TreeNode* root) {
         if(!root)return 0;
        return 1+findDepth(root);
    }
};
