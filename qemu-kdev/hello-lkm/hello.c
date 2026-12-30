#include <linux/init.h>
#include <linux/kernel.h>
#include <linux/module.h>

MODULE_LICENSE("GPL");
MODULE_AUTHOR("dev");
MODULE_DESCRIPTION("Minimal hello-world LKM pipeline validation");
MODULE_VERSION("0.1");

static int __init hello_init(void)
{
    pr_info("hello_lkm: init called\n");
    return 0;
}

static void __exit hello_exit(void)
{
    pr_info("hello_lkm: exit called\n");
}

module_init(hello_init);
module_exit(hello_exit);
