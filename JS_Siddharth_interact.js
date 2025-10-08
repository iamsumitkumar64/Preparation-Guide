// var => function scope but not block scoped( means only func{}) hoisted gives undefined
// let => both(means {}, if{} ,loops{} and func{}) hoisted gives ReferenceError due to the "temporal dead zone"
// const => block scoped (same as let) hoisted gives ReferenceError due to the "temporal dead zone"
// and must be initialized at the time of declaration.

// const a=1;
// b=2;

// console.log(delete a);
// console.log(delete b);


// // Assessment 1 withSidharth Joshi
// let i,j,num;
// let allelem = [2, 2, 3, 3, 4, 5, 6, 6, 6, 7, 8, 8];
// for(i=0;i<=allelem.length-1;){
//     num = 1;
//     for(j = i;j<=allelem.length-1 && allelem[j]==allelem[j+1];j++){
//         num++;
//     }
// 	console.log(allelem[i],' => ',num,",");
//     i = j+1;
// }
// answer
// 2  =>  2 ,
// 3  =>  2 ,
// 4  =>  1 ,
// 5  =>  1 ,
// 6  =>  3 ,
// 7  =>  1 ,
// 8  =>  2 ,


// let x;
// {
// 	let x;
// 	console.log(x);
// }
// // greet()
// console.log(x);
// let y = 5 + '5';
// console.log(y)
// y = '5' + 5
// console.log(y)
// // answer undefined undefined 55 55



// let arr = [1,2,3,4]
// let arr2 = arr;
// console.log(arr,arr2);
// arr[2] = 5;
// console.log(arr,arr2);
// // answer [ 1, 2, 3, 4 ] [ 1, 2, 3, 4 ] [ 1, 2, 5, 4 ] [ 1, 2, 5, 4 ] because array is referential datatype



// // Assessment 2 withSidharth Joshi
// function foo() {
// 	b = 5;
// 	var a = 5;
// }
// foo();
// console.log(b);
// console.log(a);
// // answer 5 undefined because b is global variable but a is function scoped variable



// var x = 1;
// function outer() {
// 	function inner() {
// 		console.log(x);
// 	}
// 	inner();
// 	var x = 2;
// }
// outer();
// // answer undefined beacuse function level variable have more priority but it initialized later with var



// let obj1 = { a: 10 };
// let obj2 = obj1;
// obj2.a = 20;
// console.log(obj1.a);
// // answer 20 because both have same reference



// x = 1;
// function outer() {
// 	function inner() {
// 		x = x + 2;
// 	}
// 	let x = 3;
// 	inner();
// 	console.log(x);
// }
// outer();
// // answer 5 beacuse block or function level variables have more priority than global or outer variables



// function a() {
// 	let count = 0;
// 	function b() {
// 		console.log(count)
// 		count++
// 	}
// 	b();
// 	return count;
// }
// console.log(a())
// // answer 0 1



// let obj = { x: 5 };
// function modify(o) {
// 	o.x = 10;
// 	o = { x: 20 };
// }
// modify(obj);
// console.log(obj.x);
// // answer 10 because o if taking reference of obj but when it create new objectt then it will dereference and got new reference from memory



// let count = 0;
// setTimeout(() => {
// 	console.log("Timeout: ", count);
// }, 1000);
// let interval = setInterval(() => {
// 	count++; console.log("Interval: ", count);
// 	if (count === 3) {
// 		clearInterval(interval);
// 	}
// }, 300);
// console.log("End");
// //answer End Interval: 1 Interval: 2 Interval: 3 Timeout: 3



// function outer() {
// 	let count = 0;
// 	return function inner() {
// 		count++; console.log(count);
// 	};
// }
// const counter1 = outer();
// counter1();
// counter1();
// const counter2 = outer();
// counter2();
// counter1();
// // answer 1 2 1 3 beacuse of clouser



// function constfuncs() {
// 	var arr = [];
// 	for (var i = 0; i < 10; i++)
// 		arr[i] = function () { return i; };
// 	return arr;
// }
// var arr1 = constfuncs();
// console.log(arr1[5]())
// //  answer 10 because var i is function scope



// let x = 10;
// function modify(y) {
// 	y = y + 5;
// }
// modify(x);
// console.log(x);
// // answer 10 because of non-referencial datatype