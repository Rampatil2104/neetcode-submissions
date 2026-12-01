class Solution {
private:
    bool isAlpha(char c){
        if(c>='0' && c<='9')return true;
        else if(c>='a' && c<='z')return true;
        else if(c>='A' && c<='Z')return true;
        else return false;
    }
public:
    bool isPalindrome(string s) {
        int st =0;
        int ed = s.size()-1;
        while(st<=ed){
            if(isAlpha(s[st]) && isAlpha(s[ed])){
                if(tolower(s[st])!=tolower(s[ed]))return false;
                else{
                    st++;
                    ed--;
                }
            }
            else if(!isAlpha(s[st]) && isAlpha(s[ed])){
                st++;
            }
            else if (isAlpha(s[st]) && !isAlpha(s[ed])){
                ed--;
            }
            else{
                st++;
                ed--;
            }
        }
        return true;
    }
};
