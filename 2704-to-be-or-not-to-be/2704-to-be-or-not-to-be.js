var expect = function(val) {
    return {
        toBe: function(anotherVal) {
            if (val === anotherVal) {
                return true;
            }
            throw new Error("Not Equal");
        },

        notToBe: function(anotherVal) {
            if (val !== anotherVal) {
                return true;
            }
            throw new Error("Equal");
        }
    };
};