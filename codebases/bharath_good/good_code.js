// ----To run  this code use command "node filename.js" with node installed --------


class Node {
  constructor(data) {
    this.data = data;
    this.next = null;
    this.prev = null;
  }
}

function createList(arr) {
  if (arr.length === 0) return null;

  let head = new Node(arr[0]);
  let current = head;

  for (let i = 1; i < arr.length; i++) {
    let newNode = new Node(arr[i]);
    current.next = newNode;
    newNode.prev = current;
    current = newNode;
  }

  return head;
}

function getMiddle(head) {
  let slow = head;
  let fast = head;

  while (fast && fast.next && fast.next.next) {
    slow = slow.next;
    fast = fast.next.next;
  }

  return slow;
}

function merge(left, right) {
  if (!left) return right;
  if (!right) return left;

  let result;

  if (left.data <= right.data) {
    result = left;
    result.next = merge(left.next, right);
    if (result.next) result.next.prev = result;
  } else {
    result = right;
    result.next = merge(left, right.next);
    if (result.next) result.next.prev = result;
  }

  result.prev = null;
  return result;
}

function mergeSort(head) {
  if (!head || !head.next) return head;

  let middle = getMiddle(head);
  let secondHalf = middle.next;

  middle.next = null;
  if (secondHalf) secondHalf.prev = null;

  const left = mergeSort(head);
  const right = mergeSort(secondHalf);

  return merge(left, right);
}

function listToArray(head) {
  const result = [];
  let current = head;

  while (current) {
    result.push(current.data);
    current = current.next;
  }

  return result;
}

// ------------------- TEST RUN -------------------

const input = "38, 27, 43, 3";

const numbers = input
  .split(",")
  .map(n => n.trim())
  .filter(n => n !== "" && !isNaN(Number(n)))
  .map(Number);

const head = createList(numbers);
const sortedHead = mergeSort(head);
const result = listToArray(sortedHead);

console.log("Sorted Output:", result);