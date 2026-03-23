// Lean compiler output
// Module: Zpnenp2.Lattice
// Imports: public import Init public import Mathlib.Data.Matrix.Basic public import Mathlib.LinearAlgebra.Matrix.Determinant.Basic public import Mathlib.Data.Int.Basic public import Mathlib.Tactic public import Zpnenp2.SubsetSum
#include <lean/lean.h>
#if defined(__clang__)
#pragma clang diagnostic ignored "-Wunused-parameter"
#pragma clang diagnostic ignored "-Wunused-label"
#elif defined(__GNUC__) && !defined(__CLANG__)
#pragma GCC diagnostic ignored "-Wunused-parameter"
#pragma GCC diagnostic ignored "-Wunused-label"
#pragma GCC diagnostic ignored "-Wunused-but-set-variable"
#endif
#ifdef __cplusplus
extern "C" {
#endif
LEAN_EXPORT lean_object* lp_zpnenp2_cjlossMatrix___boxed(lean_object*, lean_object*, lean_object*, lean_object*, lean_object*);
lean_object* lean_nat_to_int(lean_object*);
uint8_t lean_nat_dec_eq(lean_object*, lean_object*);
uint8_t lean_nat_dec_lt(lean_object*, lean_object*);
static lean_object* lp_zpnenp2_cjlossMatrix___closed__0;
static lean_object* lp_zpnenp2_cjlossMatrix___closed__1;
LEAN_EXPORT lean_object* lp_zpnenp2_cjlossMatrix(lean_object*, lean_object*, lean_object*, lean_object*, lean_object*);
lean_object* lean_int_neg(lean_object*);
static lean_object* _init_lp_zpnenp2_cjlossMatrix___closed__0() {
_start:
{
lean_object* x_1; lean_object* x_2; 
x_1 = lean_unsigned_to_nat(0u);
x_2 = lean_nat_to_int(x_1);
return x_2;
}
}
static lean_object* _init_lp_zpnenp2_cjlossMatrix___closed__1() {
_start:
{
lean_object* x_1; lean_object* x_2; 
x_1 = lean_unsigned_to_nat(1u);
x_2 = lean_nat_to_int(x_1);
return x_2;
}
}
LEAN_EXPORT lean_object* lp_zpnenp2_cjlossMatrix(lean_object* x_1, lean_object* x_2, lean_object* x_3, lean_object* x_4, lean_object* x_5) {
_start:
{
uint8_t x_6; 
x_6 = lean_nat_dec_lt(x_4, x_1);
if (x_6 == 0)
{
uint8_t x_7; 
lean_dec(x_4);
lean_dec_ref(x_2);
x_7 = lean_nat_dec_lt(x_5, x_1);
if (x_7 == 0)
{
lean_object* x_8; 
x_8 = lean_int_neg(x_3);
return x_8;
}
else
{
lean_object* x_9; 
x_9 = lp_zpnenp2_cjlossMatrix___closed__0;
return x_9;
}
}
else
{
uint8_t x_10; 
x_10 = lean_nat_dec_lt(x_5, x_1);
if (x_10 == 0)
{
lean_object* x_11; 
x_11 = lean_apply_1(x_2, x_4);
return x_11;
}
else
{
uint8_t x_12; 
lean_dec_ref(x_2);
x_12 = lean_nat_dec_eq(x_4, x_5);
lean_dec(x_4);
if (x_12 == 0)
{
lean_object* x_13; 
x_13 = lp_zpnenp2_cjlossMatrix___closed__0;
return x_13;
}
else
{
lean_object* x_14; 
x_14 = lp_zpnenp2_cjlossMatrix___closed__1;
return x_14;
}
}
}
}
}
LEAN_EXPORT lean_object* lp_zpnenp2_cjlossMatrix___boxed(lean_object* x_1, lean_object* x_2, lean_object* x_3, lean_object* x_4, lean_object* x_5) {
_start:
{
lean_object* x_6; 
x_6 = lp_zpnenp2_cjlossMatrix(x_1, x_2, x_3, x_4, x_5);
lean_dec(x_5);
lean_dec(x_3);
lean_dec(x_1);
return x_6;
}
}
lean_object* initialize_Init(uint8_t builtin);
lean_object* initialize_mathlib_Mathlib_Data_Matrix_Basic(uint8_t builtin);
lean_object* initialize_mathlib_Mathlib_LinearAlgebra_Matrix_Determinant_Basic(uint8_t builtin);
lean_object* initialize_mathlib_Mathlib_Data_Int_Basic(uint8_t builtin);
lean_object* initialize_mathlib_Mathlib_Tactic(uint8_t builtin);
lean_object* initialize_zpnenp2_Zpnenp2_SubsetSum(uint8_t builtin);
static bool _G_initialized = false;
LEAN_EXPORT lean_object* initialize_zpnenp2_Zpnenp2_Lattice(uint8_t builtin) {
lean_object * res;
if (_G_initialized) return lean_io_result_mk_ok(lean_box(0));
_G_initialized = true;
res = initialize_Init(builtin);
if (lean_io_result_is_error(res)) return res;
lean_dec_ref(res);
res = initialize_mathlib_Mathlib_Data_Matrix_Basic(builtin);
if (lean_io_result_is_error(res)) return res;
lean_dec_ref(res);
res = initialize_mathlib_Mathlib_LinearAlgebra_Matrix_Determinant_Basic(builtin);
if (lean_io_result_is_error(res)) return res;
lean_dec_ref(res);
res = initialize_mathlib_Mathlib_Data_Int_Basic(builtin);
if (lean_io_result_is_error(res)) return res;
lean_dec_ref(res);
res = initialize_mathlib_Mathlib_Tactic(builtin);
if (lean_io_result_is_error(res)) return res;
lean_dec_ref(res);
res = initialize_zpnenp2_Zpnenp2_SubsetSum(builtin);
if (lean_io_result_is_error(res)) return res;
lean_dec_ref(res);
lp_zpnenp2_cjlossMatrix___closed__0 = _init_lp_zpnenp2_cjlossMatrix___closed__0();
lean_mark_persistent(lp_zpnenp2_cjlossMatrix___closed__0);
lp_zpnenp2_cjlossMatrix___closed__1 = _init_lp_zpnenp2_cjlossMatrix___closed__1();
lean_mark_persistent(lp_zpnenp2_cjlossMatrix___closed__1);
return lean_io_result_mk_ok(lean_box(0));
}
#ifdef __cplusplus
}
#endif
