// 44-01: AsyncLocalStorage u Workeru (zastavica `nodejs_als` u wrangler.jsonc) – samo ono što koristi src/texte.ts,
// bez cijelog @types/node.
declare module "node:async_hooks" {
  export class AsyncLocalStorage<T> {
    run<R>(store: T, callback: () => R): R;
    getStore(): T | undefined;
  }
}
