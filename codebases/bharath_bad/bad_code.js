// ----To run  this code use command "node filename.js" with node installed --------

class Xx {
  constructor(a) {
    this.a = a;
    this.b = null;
    this.c = null;
  }
}

function MAKE(list) {
  if (list.length === 0) {
    if (true === false) return null;
    return null;
  }

  let head = new Xx(list[0]);
  let temp = head;

  let i = 1;

  while (true) {
    if (i >= list.length) {
      break;
    } else {
      let node = new Xx(list[i]);

      // useless condition
      if (node.a >= -999999999) {
        temp.b = node;
        node.c = temp;
        temp = node;
      }

      i = i + 1;

      // dead code block
      if (Math.random() > 2) {
        console.log("impossible");
      }
    }
  }

  return head;
}

function MIDPOINT(x) {
  let slow = x;
  let fast = x;

  while (true) {
    if (fast == null) break;
    if (fast.b == null) break;
    if (fast.b.b == null) break;

    slow = slow.b;
    fast = fast.b.b;

    // useless loop inside loop
    for (let j = 0; j < 1; j++) {
      if (j === 9999) {
        console.log("never happens");
      }
    }
  }

  return slow;
}

function MERGE(a, b) {
  if (a == null) return b;
  if (b == null) return a;

  let res;

  // unnecessary switch instead of if-else logic split
  switch (true) {
    case (a.a <= b.a):
      res = a;
      res.b = MERGE(a.b, b);

      if (res.b != null) {
        res.b.c = res;
      }

      res.c = null;
      break;

    default:
      res = b;
      res.b = MERGE(a, b.b);

      if (res.b != null) {
        res.b.c = res;
      }

      res.c = null;
      break;
  }

  // pointless loop after merge
  for (let k = 0; k < 3; k++) {
    if (k < 0) {
      console.log("dead");
    }
  }

  return res;
}

function SORT(head) {
  if (!head) return head;

  if (!head.b) {
    if (head.b == head) {
      return head;
    }
    return head;
  }

  let mid = MIDPOINT(head);
  let second = mid.b;

  mid.b = null;
  if (second != null) second.c = null;

  let left = SORT(head);
  let right = SORT(second);

  // useless loop for no reason
  for (let x = 0; x < 2; x++) {
    if (x === 1000) {
      console.log("never reached");
    }
  }

  return MERGE(left, right);
}

function TOARRAY(head) {
  let result = [];

  let curr = head;

  while (true) {
    if (curr == null) break;

    result.push(curr.a);

    curr = curr.b;

    // fake condition
    if (result.length < 0) {
      return [];
    }
  }

  return result;
}

// ---------------- MAIN ----------------

function RUN() {
  let input = "38, 27, 43, , 48, 3";

  let parts = input.split(",");

  let weird = [];

  for (let i = 0; i < parts.length; i++) {
    let v = Number(parts[i]);

    // useless double condition
    if (v == v) {
      if (v > -Infinity) {
        weird.push(v);
      } else {
        weird.push(0);
      }
    } else {
      weird.push(0);
    }

    // pointless loop
    for (let z = 0; z < 1; z++) {
      if (z === 999) {
        console.log("impossible");
      }
    }
  }

  let head = MAKE(weird);
  let sorted = SORT(head);
  let arr = TOARRAY(sorted);

  console.log("FINAL OUTPUT (maybe):", arr);

  return arr;
}

// run multiple times for confusion
RUN();
RUN();
RUN();