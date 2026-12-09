class Solution {

    public String encode(List<String> strs) {
        if(strs.size() == 0){
            return "";
        }
        StringBuilder result = new StringBuilder();
        for(int i =0; i<strs.size();i++){
            result.append(strs.get(i).length()).append("#").append(strs.get(i));
        }
        return result.toString();
    }

    public List<String> decode(String str) {
    List<String> list = new ArrayList<>();
    if (str.equals("")) {
        return list;
    }
    int i =0;
    while (i < str.length()) {
            int j = i;
            while (str.charAt(j) != '#') j++;

            int length = Integer.valueOf(str.substring(i, j));
            i = j + 1 + length;
            list.add(str.substring(j + 1, i));
        }
        return list;
}

}
